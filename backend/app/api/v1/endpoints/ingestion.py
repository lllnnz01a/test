from __future__ import annotations

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.db.session import get_db
from app.models.user import User
from app.services.ingestion.csv_upload import CsvUploadService

router = APIRouter(prefix="/ingestion", tags=["ingestion"])


@router.post("/upload/csv")
async def upload_csv(
    account_id: int,
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> dict[str, int]:
    # TODO: authorize that the account belongs to the current user
    content = await file.read()
    service = CsvUploadService()
    transactions = service.parse(content, account_id)
    normalized = service.normalize(transactions)
    # TODO: persist normalized payload via SQLAlchemy bulk operations
    inserted = len(normalized)
    return {"inserted": inserted}
