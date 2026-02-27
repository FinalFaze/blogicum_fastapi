from datetime import datetime
from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    title: str
    description: str = ""
    slug: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    slug: str | None = None


class CategoryOut(CategoryBase):
    id: int

    class Config:
        from_attributes = True


class LocationBase(BaseModel):
    name: str


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: str | None = None


class LocationOut(LocationBase):
    id: int

    class Config:
        from_attributes = True


class PostBase(BaseModel):
    title: str
    text: str
    pub_date: datetime | None = None
    is_published: bool = True
    author_id: int = Field(..., ge=1)
    category_id: int = Field(..., ge=1)
    location_id: int | None = Field(default=None, ge=1)


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: str | None = None
    text: str | None = None
    pub_date: datetime | None = None
    is_published: bool | None = None
    author_id: int | None = Field(default=None, ge=1)
    category_id: int | None = Field(default=None, ge=1)
    location_id: int | None = Field(default=None, ge=1)


class PostOut(PostBase):
    id: int
    pub_date: datetime

    class Config:
        from_attributes = True


class CommentBase(BaseModel):
    text: str
    author_id: int = Field(..., ge=1)
    post_id: int = Field(..., ge=1)


class CommentCreate(CommentBase):
    pass


class CommentUpdate(BaseModel):
    text: str | None = None


class CommentOut(CommentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
