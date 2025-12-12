from pydantic import BaseModel, EmailStr, Field
from typing import Optional


# -------------------------------
# Schema for Organization Creation
# -------------------------------
class CreateOrgRequest(BaseModel):
    organization_name: str = Field(..., min_length=3)
    email: EmailStr
    password: str = Field(..., min_length=6)


# -------------------------------
# Metadata returned after org creation
# -------------------------------
class OrgMetadata(BaseModel):
    organization_name: str
    collection_name: str
    admin_email: EmailStr


# -------------------------------
# Admin Login Schema
# -------------------------------
class AdminLoginReq(BaseModel):
    email: EmailStr
    password: str


# -------------------------------
# Token Response Schema
# -------------------------------
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
