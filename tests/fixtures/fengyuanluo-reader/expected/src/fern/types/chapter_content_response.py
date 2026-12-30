

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .book import Book
from .chapter import Chapter


class ChapterContentResponse(UniversalBaseModel):
    content: str
    title: typing.Optional[str] = None
    chapter: typing.Optional[Chapter] = None
    book: typing.Optional[Book] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
