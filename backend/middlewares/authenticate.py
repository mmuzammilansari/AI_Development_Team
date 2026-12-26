import os
import secrets

from fastapi import Request
from fastapi.responses import JSONResponse

# Everything else needs the key, so a new route is protected by default.
PUBLIC_PATHS = {"/", "/docs", "/openapi.json"}


async def api_authenticate_key(request: Request, call_next):
    # scope["path"] is what the router matches; request.url also depends on the Host header
    if request.scope["path"] in PUBLIC_PATHS:
        return await call_next(request)

    expected = os.getenv("AUTHENTICATED_KEY", "")
    if not expected:  # never run open because of a missing variable
        return JSONResponse({"detail": "AUTHENTICATED_KEY is not configured on the backend."}, 503)

    supplied = request.headers.get("X-API-KEY", "")
    if not secrets.compare_digest(supplied.encode(), expected.encode()):
        return JSONResponse({"detail": "API key is missing or invalid."}, 403)

    return await call_next(request)
