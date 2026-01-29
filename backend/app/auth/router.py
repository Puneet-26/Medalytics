from fastapi import APIRouter, Depends, HTTPException, status, Form, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from sqlalchemy.orm import Session
from backend.database.mongo import get_db
from .security import get_password_hash, verify_password, create_access_token
from fastapi.templating import Jinja2Templates
from .middleware import user_context

router = APIRouter(prefix="/auth", tags=["auth"])
templates = Jinja2Templates(directory="frontend/templates")
templates.context_processors.append(user_context)

@router.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})

@router.post("/signup")
async def signup(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    try:
        # Check if user already exists
        db_user = db["users"].find_one({"email": email})
        if db_user:
            return templates.TemplateResponse("signup.html", {
                "request": request, 
                "error": "Email already registered"
            })
        
        # Create new user
        hashed_password = get_password_hash(password)
        new_user = {
            "full_name": full_name,
            "email": email,
            "hashed_password": hashed_password
        }
        db["users"].insert_one(new_user)
        # Ensure index for email
        db["users"].create_index("email", unique=True)
        
        return RedirectResponse(url="/auth/login?msg=Account created successfully", status_code=status.HTTP_303_SEE_OTHER)
    except Exception as e:
        print(f"CRITICAL SIGNUP ERROR: {e}")
        return templates.TemplateResponse("signup.html", {
            "request": request,
            "error": f"Registration failed: {str(e)}"
        })

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request, msg: str = None):
    return templates.TemplateResponse("login.html", {"request": request, "msg": msg})

@router.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db = Depends(get_db)
):
    try:
        db_user = db["users"].find_one({"email": email})
        if not db_user or not verify_password(password, db_user["hashed_password"]):
            return templates.TemplateResponse("login.html", {
                "request": request, 
                "error": "Invalid email or password"
            })
        
        # Create JWT token
        access_token = create_access_token(data={"sub": db_user["email"], "name": db_user["full_name"]})
        
        response = RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
        response.set_cookie(key="access_token", value=f"Bearer {access_token}", httponly=True)
        return response
    except Exception as e:
        print(f"CRITICAL LOGIN ERROR: {e}")
        import traceback
        traceback.print_exc()
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error": f"Login failed: {str(e)}"
        })

@router.get("/logout")
async def logout():
    response = RedirectResponse(url="/auth/login")
    response.delete_cookie("access_token")
    return response
