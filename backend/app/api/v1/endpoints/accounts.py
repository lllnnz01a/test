from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api import deps
from app.db.session import get_db
from app.models.account import Account
from app.models.user import User
from app.schemas.account import AccountCreate, AccountRead

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("", response_model=AccountRead, status_code=status.HTTP_201_CREATED)
async def create_account(
    account_in: AccountCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> AccountRead:
    account = Account(
        institution_id=account_in.institution_id,
        owner_id=current_user.id,
        kind=account_in.kind,
        currency=account_in.currency,
        iban_or_ref=account_in.iban_or_ref,
        display_name=account_in.display_name,
    )
    db.add(account)
    await db.commit()
    await db.refresh(account)
    return AccountRead.model_validate(account)


@router.get("", response_model=list[AccountRead])
async def list_accounts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> list[AccountRead]:
    stmt = select(Account).where(Account.owner_id == current_user.id)
    result = await db.execute(stmt)
    accounts = result.scalars().all()
    return [AccountRead.model_validate(account) for account in accounts]


@router.get("/{account_id}", response_model=AccountRead)
async def get_account(
    account_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> AccountRead:
    stmt = select(Account).where(Account.id == account_id, Account.owner_id == current_user.id)
    result = await db.execute(stmt)
    account = result.scalars().first()
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    return AccountRead.model_validate(account)
