from src.app.core.db_connection import Base
from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
class Songs(Base):
      #TODO: implement songs sql table schema which we use overall the project
        __tablename__ = "songs"
        song_id: Mapped[int] = mapped_column(
                primary_key=True,
                autoincrement=True
        )

        title: Mapped[str] = mapped_column(String(200))
        duration: Mapped[int] = mapped_column(Integer,
                                              nullable=False)

        uploaded_by: Mapped[int] = mapped_column(
                ForeignKey("creators.creator_id"),
                nullable=False
        )


