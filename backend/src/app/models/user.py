from src.app.core.db_connection import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class User(Base):
      #TODO: implement user sql table schema which we use overall the project
        __tablename__ = "users"

        user_id: Mapped[int] = mapped_column(
                primary_key=True, autoincrement=True
        )

        username: Mapped[str] = mapped_column(String(100),
                                              nullable=False,
                                              )

        email: Mapped[str] = mapped_column(String(255),
                                           unique=True,
                                           nullable=False)
    

