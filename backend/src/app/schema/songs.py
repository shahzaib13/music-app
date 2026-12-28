from datetime import datetime
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator

Title = Annotated[str, Field(min_length=1, max_length=200)]
Genre = Annotated[str, Field(min_length=2, max_length=50)]
Color = Annotated[str, Field(pattern=r"^#[0-9a-fA-F]{6}$")]
Lyrics = Annotated[str, Field(max_length=10_000)]
Tag = Annotated[str, Field(min_length=1, max_length=30)]
Tags = Annotated[list[Tag], Field(max_length=10)]
Duration = Annotated[int, Field(gt=0, le=3600)]


class Song(BaseModel):
    """Main song schema used inside the backend."""
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    cover_photo_url: str | None = None
    genre: str
    color: str | None = None
    lyrics: str | None = None
    tags: list[str] = Field(default_factory=list)
    duration_sec: int
    likes_count: int = 0
    created_by: UUID
    created_at: datetime
    updated_at: datetime


# ---------- Request models ----------
class SongRequest(BaseModel):
    # created_by and likes_count are set by the backend, so they are rejected here
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    @field_validator("tags", check_fields=False)
    @classmethod
    def clean_tags(cls, value):
        if value is None:
            return value
        # lowercase and remove duplicates, keeping the order
        return list(dict.fromkeys(tag.lower() for tag in value))

    @field_validator("featured_artist_ids", check_fields=False)
    @classmethod
    def unique_artists(cls, value):
        return value if value is None else list(dict.fromkeys(value))


class SongUpload(SongRequest):
    title: Title
    genre: Genre
    duration_sec: Duration
    cover_photo_url: HttpUrl | None = None
    color: Color | None = None
    lyrics: Lyrics | None = None
    tags: Tags = Field(default_factory=list)
    # other singers; the uploader is added by the backend as the primary artist
    featured_artist_ids: list[UUID] = Field(default_factory=list, max_length=10)


class SongUpdate(SongRequest):
    title: Title | None = None
    genre: Genre | None = None
    cover_photo_url: HttpUrl | None = None
    color: Color | None = None
    lyrics: Lyrics | None = None
    tags: Tags | None = None
    featured_artist_ids: list[UUID] | None = Field(default=None, max_length=10)

    @field_validator("title", "genre", "tags", "featured_artist_ids")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")
        return value


# ---------- Response model ----------
class SongResponse(Song):
    artist_ids: list[UUID] = Field(default_factory=list)
