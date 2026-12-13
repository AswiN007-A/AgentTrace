
# Intentionally vulnerable local training endpoint.
# Uses synthetic data only.

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)
from pydantic import BaseModel
from security.authentication import authenticate
from agent.vulnerable_agent import VulnerableAgent


router = APIRouter(
    prefix="/lab",
    tags=["Security Lab"]
)

bearer_scheme = HTTPBearer(auto_error=False)


class AgentRequest(BaseModel):
    document_id: str


@router.post("/agent/run")
def run_agent(
    request: AgentRequest,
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

    agent = VulnerableAgent(role)

    return agent.run(request.document_id)
