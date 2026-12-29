

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchBook(UniversalBaseModel):
    book_url: typing_extensions.Annotated[str, FieldMetadata(alias="bookUrl"), pydantic.Field(alias="bookUrl")]
    origin: str
    origin_name: typing_extensions.Annotated[str, FieldMetadata(alias="originName"), pydantic.Field(alias="originName")]
    type: int
    name: str
    author: str
    kind: typing.Optional[str] = None
    cover_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="coverUrl"), pydantic.Field(alias="coverUrl")
    ] = None
    intro: typing.Optional[str] = None
    word_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="wordCount"), pydantic.Field(alias="wordCount")
    ] = None
    latest_chapter_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="latestChapterTitle"), pydantic.Field(alias="latestChapterTitle")
    ] = None
    toc_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tocUrl"), pydantic.Field(alias="tocUrl")
    ] = None
    time: typing.Optional[int] = None
    variable: typing.Optional[str] = None
    origin_order: typing_extensions.Annotated[
        int, FieldMetadata(alias="originOrder"), pydantic.Field(alias="originOrder")
    ]
    chapter_word_count_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chapterWordCountText"), pydantic.Field(alias="chapterWordCountText")
    ] = None
    chapter_word_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="chapterWordCount"), pydantic.Field(alias="chapterWordCount")
    ] = None
    respond_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respondTime"), pydantic.Field(alias="respondTime")
    ] = None
    origins: typing.List[str] = pydantic.Field()
    """
    All source URLs merged into this result by name and author.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
