from fastapi import Request
from backend.app.auth.security import decode_access_token

async def auth_middleware(request: Request, call_next):
    # Get token from cookie
    token = request.cookies.get("access_token")
    user = None
    
    if token and token.startswith("Bearer "):
        token = token[7:]
        payload = decode_access_token(token)
        if payload:
            user = payload
            
    # Attach user info to request state so templates can see it
    request.state.user = user
    
    response = await call_next(request)
    return response

def user_context(request: Request):
    """Context processor for Jinja2 templates to access user info easily"""
    return {"user": getattr(request.state, "user", None)}
