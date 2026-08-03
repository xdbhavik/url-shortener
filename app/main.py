from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

import os
from app import crud, models, schemas
from app.database import Base, engine, get_db

from app.config import BASE_URL
app = FastAPI(
    title = "URL Shortener using FastAPI"
)
Base.metadata.create_all(bind=engine)

@app.post(
    "/shorten",
    response_model = schemas.URLResponse,
    status_code=201,
    summary="Create a shortened URL",
    description="Creates or returns a shortened URL for the provided URL.",
)

def shorten_url(
        request: schemas.URLRequest,
        db: Session = Depends(get_db),
):
    url = crud.create_short_url(
        db=db,
        original_url=str(request.url),
    )
    return {
        "short_url": f"{BASE_URL}/{url.short_code}",
    }

@app.get(
    "/{short_code}",
    summary="Redirect to the original URL",
)
def redirect_url(
        short_code: str,
        db: Session = Depends(get_db),
):
    url = crud.get_url_by_code(
        db,
        short_code
    )
    if url is None:
        raise HTTPException(
            status_code = 404,
            detail = "Short URL not found"
        )

    return RedirectResponse(
        url=url.original_url,
    )