from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import URL
from app.utils import generate_short_code

def create_short_url(db: Session, original_url:str):
    existing_url = db.scalar(
        select(URL).where(URL.original_url == original_url)
    )
    if existing_url:
        return existing_url
    while(True):
        short_code = generate_short_code()
        existing = db.scalar (select(URL).where(URL.short_code == short_code))

        if existing is None:
            break

    new_url = URL(
        original_url=original_url,
        short_code=short_code,
    )

    db.add(new_url)
    db.commit()

    db.refresh(new_url)

    return new_url


def get_url_by_code(db: Session, short_code:str):
    return db.scalar(
        select(URL).where(URL.short_code == short_code)
    )