from fastapi import APIRouter

router = APIRouter()

@router.post("/register_user")
async def register_user():
    pass

@router.post("/register_creator")
async def register_creator():
    pass
# login pages
@router.get("/login_user")
async def login_user():
    pass

@router.get("/login_creator")
async def login_creator():
    pass

@router.post("/verify-email")
async def verify_email():
    pass

@router.get("/resend-otp")
async def resend_otp():
    pass

@router.post("/logout")
async def logout():
    pass