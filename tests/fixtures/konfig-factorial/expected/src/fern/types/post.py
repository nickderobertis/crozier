

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_type import PostType


class Post(UniversalBaseModel):
    id: typing.Optional[int] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    type: typing.Optional[PostType] = None
    allow_comments_and_reactions: typing.Optional[bool] = None
    location: typing.Optional[str] = None
    published_at: typing.Optional[str] = None
    starts_at: typing.Optional[str] = None
    ends_at: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    updated_at: typing.Optional[str] = None
    visits_count: typing.Optional[int] = None
    comments_count: typing.Optional[int] = None
    reactions_count: typing.Optional[int] = None
    cover_image_url: typing.Optional[str] = None
    author_id: typing.Optional[int] = None
    posts_group_id: typing.Optional[int] = None
    target_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
