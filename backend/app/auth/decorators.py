from functools import wraps
from fastapi import Request, HTTPException, status
from fastapi.responses import RedirectResponse

def login_required(f):
    @wraps(f)
    async def decorated_function(request: Request, *args, **kwargs):
        # The user object is attached to request.state by the auth_middleware
        user = getattr(request.state, "user", None)
        
        if not user:
            # If not authenticated, redirect to login with a message
            return RedirectResponse(
                url="/auth/login?error=Authentication required to access diagnostic tests", 
                status_code=status.HTTP_303_SEE_OTHER
            )
        
        return await f(request, *args, **kwargs)
    
    return decorated_function
