import os

from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)
from pydantic import BaseModel

from security.authentication import authenticate
from security.authorization import is_authorized

from api.lab_routes import router as lab_router
from api.agent_routes import router as agent_router


app = FastAPI(
    title="AgentTrace",
    description="AI Agent Security Auditing Tool",
    version="0.1.0"
)


app.include_router(agent_router)


LAB_MODE = os.getenv(
    "AGENTTRACE_LAB_MODE",
    "0"
) == "1"


if LAB_MODE:
    app.include_router(lab_router)


bearer_scheme = HTTPBearer(auto_error=False)


class ActionRequest(BaseModel):
    action: str


@app.get("/")
def home():
    return {
        "project": "AgentTrace",
        "version": "0.1.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/authorize")
def authorize(
    request: ActionRequest,
    credentials: HTTPAuthorizationCredentials = Depends(
        bearer_scheme
    )
):

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"}
        )

    role = authenticate(credentials.credentials)

    if role is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    if not is_authorized(role, request.action):
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return {
        "role": role,
        "action": request.action,
        "authorized": True
    }

