from fastapi import APIRouter, HTTPException
from ..schemas import CreateOrgRequest, OrgMetadata
from ..db import master_db, client
from ..auth import hash_password
import re


router = APIRouter(prefix="/org", tags=["Organization"])


# Utility function to make safe MongoDB collection names
def _safe_collection_name(name: str) -> str:
    s = re.sub(r'\W+', '_', name.strip().lower())
    return f"org_{s}"


# -----------------------------------------
# Endpoint: Create Organization
# -----------------------------------------
@router.post("/create", response_model=OrgMetadata)
async def create_organization(req: CreateOrgRequest):
    org_name = req.organization_name.strip()

    # Check if org already exists
    existing = await master_db.organizations.find_one({
        "organization_name": org_name
    })

    if existing:
        raise HTTPException(status_code=400, detail="Organization already exists")

    # Generate dynamic collection name
    collection_name = _safe_collection_name(org_name)

    # Create admin user with hashed password
    admin_doc = {
        "email": req.email.lower(),
        "password": hash_password(req.password),
        "organization_name": org_name
    }
    admin_insert = await master_db.admins.insert_one(admin_doc)

    # Create dynamic collection for this organization
    org_collection = master_db[collection_name]
    await org_collection.insert_one({"_meta": f"Dynamic collection for {org_name}"})

    # Insert metadata into organizations table
    metadata = {
        "organization_name": org_name,
        "collection_name": collection_name,
        "admin_email": req.email,
        "admin_ref": str(admin_insert.inserted_id)
    }

    await master_db.organizations.insert_one(metadata)

    return {
        "organization_name": org_name,
        "collection_name": collection_name,
        "admin_email": req.email
    }
