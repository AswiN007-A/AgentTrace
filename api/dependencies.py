from fastapi import Depends, HTTPException
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from security.authentication import authenticate


bearer_scheme = HTTPBearer(auto_error=False)


def get_authenticated_role(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    )
) -> str:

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

    return role
