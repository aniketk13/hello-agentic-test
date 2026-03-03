"""FastAPI application with health check, greeting, and echo endpoints."""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any

app = FastAPI(
    title="Hello Agentic API",
    description="A simple FastAPI app created by the Agentic Gateway.",
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# Request / Response Models
# ---------------------------------------------------------------------------

class EchoRequest(BaseModel):
    """Request body for the /echo endpoint."""

    payload: dict[str, Any]


class EchoResponse(BaseModel):
    """Response body for the /echo endpoint."""

    echoed: dict[str, Any]


class HealthResponse(BaseModel):
    """Response body for the health-check endpoint."""

    status: str
    message: str


class GreetResponse(BaseModel):
    """Response body for the greeting endpoint."""

    greeting: str


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@app.get("/", response_model=HealthResponse, summary="Health Check")
def health_check() -> HealthResponse:
    """
    Health-check endpoint.

    Returns a simple status message to confirm the service is running.

    Returns
    -------
    HealthResponse
        JSON object with ``status`` and ``message`` fields.
    """
    return HealthResponse(status="ok", message="Service is up and running!")


@app.get("/greet/{name}", response_model=GreetResponse, summary="Greet a User")
def greet(name: str) -> GreetResponse:
    """
    Return a personalised greeting for the given name.

    Parameters
    ----------
    name : str
        The name of the person to greet (path parameter).

    Returns
    -------
    GreetResponse
        JSON object containing a ``greeting`` string.
    """
    return GreetResponse(greeting=f"Hello, {name}! Welcome to the Agentic Gateway.")


@app.post("/echo", response_model=EchoResponse, summary="Echo JSON Body")
def echo(body: EchoRequest) -> EchoResponse:
    """
    Echo back the JSON body sent by the client.

    Parameters
    ----------
    body : EchoRequest
        Request body containing a ``payload`` dictionary.

    Returns
    -------
    EchoResponse
        JSON object with the original ``payload`` nested under ``echoed``.
    """
    return EchoResponse(echoed=body.payload)


# ---------------------------------------------------------------------------
# Entry-point (for local dev: python main.py)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
