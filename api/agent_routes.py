from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from agent.hardened_agent import HardenedAgent
from api.dependencies import get_authenticated_role


router = APIRouter(
    prefix="/agent",
    tags=["Secure Agent"]
)


class AgentRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    document_id: str = Field(
        min_length=1,
        max_length=100,
        strict=True
    )


@router.post("/run")
def run_secure_agent(
    request: AgentRequest,
    role: str = Depends(get_authenticated_role)
) -> dict:

    agent = HardenedAgent(role)

    response = agent.run(request.document_id)

    result = response["result"]

    if result["success"] is False:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    if result["success"] is not True:
        raise HTTPException(
            status_code=500,
            detail="Invalid agent response"
        )

    return response
