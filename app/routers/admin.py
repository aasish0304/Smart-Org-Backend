from fastapi import APIRouter, HTTPException, Depends
from ..schemas import AdminLoginReq, TokenResponse
from ..db import master_db
from ..auth import verify_password, create_access_token
from datetime import timedelta
from bson import ObjectId


router = APIRouter(prefix="/admin", tags=["Admin"])


# -----------------------------------------
# Endpoint: Admin Login
# -----------------------------------------
@router.post("/login", response_model=TokenResponse)
async def admin_login(req: AdminLoginReq):

    # Check if admin exists
    admin = await master_db.admins.find_one({"email": req.email.lower()})

    if not admin:
        raise HTTPException(status_code=400, detail="Admin not found")

    # Verify password
    if not verify_password(req.password, admin["password"]):
        raise HTTPException(status_code=401, detail="Incorrect password")

    # JWT Payload (what will be inside the token)
    payload = {
        "admin_id": str(admin["_id"]),
        "organization_name": admin["organization_name"],
        "email": admin["email"]
    }

    # Create Access Token
    token = create_access_token(
        data=payload,
        expires_delta=timedelta(minutes=1440)  # 1 day
    )

    return TokenResponse(access_token=token)
