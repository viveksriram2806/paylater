from app.model import UserAuth
from app.core.security import hash_password, verify_password

def create_auth_user(db, payload):
    auth = UserAuth(
        user_id=payload.user_id,
        email=payload.email,
        password_hash=hash_password(payload.password)
    )
    db.add(auth)
    db.commit()
    db.refresh(auth)
    return auth


def authenticate(db, email: str, password: str):
    auth = db.query(UserAuth).filter(UserAuth.email == email).first()
    if not auth:
        return None

    if not verify_password(password, auth.password_hash):
        return None

    return auth
