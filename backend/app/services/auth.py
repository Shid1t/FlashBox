from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.core.security import verify_password, get_password_hash, create_access_token


class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, user_data: UserCreate) -> User:
        existing_user = self.db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise ValueError("Email already registered")
        
        user = User(
            email=user_data.email,
            password_hash=get_password_hash(user_data.password),
            nickname=user_data.nickname
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def authenticate_user(self, user_data: UserLogin) -> User:
        user = self.db.query(User).filter(User.email == user_data.email).first()
        if not user:
            raise ValueError("Invalid email or password")
        if not verify_password(user_data.password, user.password_hash):
            raise ValueError("Invalid email or password")
        return user

    def create_token(self, user: User) -> str:
        access_token = create_access_token(data={"sub": str(user.id)})
        return access_token

    def get_user_by_id(self, user_id: int) -> User:
        return self.db.query(User).filter(User.id == user_id).first()
