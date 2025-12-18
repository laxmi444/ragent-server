# this file is to verify and extract the current user's clerk id.
import os
from fastapi import Request, HTTPException
from clerk_backend_api import AuthenticateRequestOptions, Clerk

# initialize Clerk client with secret key
clerk_client = Clerk(bearer_auth=os.getenv('CLERK_SECRET_KEY'))

ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000').split(',')

def get_current_user(request: Request) -> str:
    try:
        # authenticate the request with proper authorized parties
        request_state = clerk_client.authenticate_request(
            request,
            AuthenticateRequestOptions(
                authorized_parties=["http://localhost:3000"]  # ✅ fixed
            )
        )

        if not request_state.is_signed_in:
            raise HTTPException(status_code=401, detail='Not Authenticated')

        clerk_id = request_state.payload.get("sub")  # sub = user ID

        if not clerk_id:
            raise HTTPException(status_code=401, detail="Invalid token")

        return clerk_id

    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=f"Authentication failed: {str(e)}"
        )
