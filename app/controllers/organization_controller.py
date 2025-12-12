from app.db import master_db, client
from app.schemas import CreateOrgRequest
from app.auth import hash_password
import re


class OrganizationController:

    def __init__(self):
        self.org_collection = master_db.organizations
        self.admin_collection = master_db.admins

    def _safe_collection_name(self, name: str) -> str:
        """Convert organization name into a valid MongoDB collection name."""
        s = re.sub(r'\W+', '_', name.strip().lower())
        return f"org_{s}"

    async def create_organization(self, req: CreateOrgRequest):
        org_name = req.organization_name.strip()

        # 1. Check if organization already exists
        existing = await self.org_collection.find_one({"organization_name": org_name})
        if existing:
            return {"error": "Organization already exists"}

        # 2. Create safe collection name
        coll_name = self._safe_collection_name(org_name)

        # 3. Insert admin user
        admin_doc = {
            "email": req.email.lower(),
            "password": hash_password(req.password),
            "organization_name": org_name
        }
        res = await self.admin_collection.insert_one(admin_doc)

        # 4. Create organization-specific collection
        org_coll = client[master_db.name][coll_name]
        await org_coll.insert_one({"_meta": f"collection for {org_name}"})

        # 5. Store metadata
        metadata = {
            "organization_name": org_name,
            "collection_name": coll_name,
            "admin_ref": res.inserted_id
        }
        await self.org_collection.insert_one(metadata)

        return {
            "organization_name": org_name,
            "collection_name": coll_name,
            "admin_email": req.email
        }
