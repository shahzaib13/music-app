from src.app.core.db_connection import Base
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column


class Creator(Base):
      #TODO: implement creator sql table schema which we use overall the project
        __tablename__ = "creators"

        creator_id: Mapped[int] = mapped_column(
                primary_key=True, 
                autoincrement=True
        )

        stage_name: Mapped[str] = mapped_column(String(100),
                                                nullable=False)

        bio: Mapped[str | None] = mapped_column(String(500),
                                                nullable=True)


