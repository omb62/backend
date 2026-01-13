from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import UserRegister, UserProfileUpdate, UserOut
from app.schemas.tac import TACRequest, TACVerify
from app.crud import user as user_crud, tac as tac_crud
from app.core.email_utils import send_email
from app.core.security import create_access_token, get_current_user
from app.core.ocr import extract_text
from app.core.id_parser import parse_malaysia_id
from app.db.session import get_db
from app.core.recaptcha import verify_recaptcha


router = APIRouter()

@router.post("/register", response_model=UserOut)
async def register_user(
    payload: UserRegister,
    db: AsyncSession = Depends(get_db),
):
    valid = await verify_recaptcha(payload.recaptcha_token)
    if not valid:
        raise HTTPException(status_code=400, detail="Invalid reCAPTCHA")

    existing = await user_crud.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user = await user_crud.register_user(
        db,
        email=payload.email,
        phone_number=payload.phone_number,
        full_name=payload.full_name,
    )
    return user

@router.post("/request-tac")
async def request_tac(payload: TACRequest, db: AsyncSession = Depends(get_db)):
    code = await tac_crud.create_tac(db, payload.email)
    await send_email(
        payload.email,
        "Your TAC Code",
        f"Your TAC code is {code}"
    )
    return {"message": "TAC sent"}

@router.post("/verify-tac")
async def verify_tac(payload: TACVerify, db: AsyncSession = Depends(get_db)):
    tac = await tac_crud.verify_tac(db, payload.email, payload.code)
    if not tac:
        raise HTTPException(status_code=400, detail="Invalid or expired TAC")

    user = await user_crud.get_or_create_user(db, payload.email)
    access_token = create_access_token(subject=user.email)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "verification_status": user.verification_status,
    }

@router.get("/me", response_model=UserOut)
async def get_me(current_user=Depends(get_current_user)):
    return current_user

@router.post("/upload-id", response_model=UserOut)
async def upload_national_id(
    id_image: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    path = f"app/uploads/id_cards/{current_user.id}_{id_image.filename}"

    with open(path, "wb") as f:
        f.write(await id_image.read())

    text = extract_text(path)
    extracted = parse_malaysia_id(text)

    user = await user_crud.save_extracted_data(
        db, current_user, extracted, path
    )

    return user

@router.post("/update-profile", response_model=UserOut)
async def update_profile(
    payload: UserProfileUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    user = await user_crud.update_profile(
        db,
        current_user,
        payload.dict(exclude_unset=True),
    )

    if user.national_id_number and user.full_name:
        user.is_verified = True
        user.verification_status = "verified"
        await db.commit()

    return user
