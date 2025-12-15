from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database import supabase

router = APIRouter( #initialize the api router
    tags=["users"] #give tag of users
)

@router.post("/create-user") # webhook endpoint for clerk to create user in our database
async def clerk_webhook(webhook_data: dict):

    try:
        event_type = webhook_data.get("type")

        if event_type != "user.created":
            return {"message": "Event ignored"}

        user_data = webhook_data.get("data", {})
        clerk_id = user_data.get("id")

        if not clerk_id:
            raise HTTPException(status_code=400, detail="No user ID in webhook")

        result = supabase.table("users").insert({
            "clerk_id": clerk_id
        }).execute()

        return {
            "message": "User created successfully",
            "data": result.data[0]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Webhook processing failed: {str(e)}"
        )

    # we can only provide this api endpoint to the clerk webhook after we have deployed the code to the server. because clerk cannot call the endpoint that is in our computer's local host