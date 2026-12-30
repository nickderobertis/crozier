

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Book(UniversalBaseModel):
    book_url: typing_extensions.Annotated[str, FieldMetadata(alias="bookUrl"), pydantic.Field(alias="bookUrl")]
    toc_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tocUrl"), pydantic.Field(alias="tocUrl")
    ] = None
    origin: str
    origin_name: typing_extensions.Annotated[str, FieldMetadata(alias="originName"), pydantic.Field(alias="originName")]
    name: str
    author: str
    kind: typing.Optional[str] = None
    custom_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customTag"), pydantic.Field(alias="customTag")
    ] = None
    cover_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="coverUrl"), pydantic.Field(alias="coverUrl")
    ] = None
    custom_cover_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customCoverUrl"), pydantic.Field(alias="customCoverUrl")
    ] = None
    intro: typing.Optional[str] = None
    custom_intro: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customIntro"), pydantic.Field(alias="customIntro")
    ] = None
    charset: typing.Optional[str] = None
    type: int
    group: typing.Optional[int] = None
    latest_chapter_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="latestChapterTitle"), pydantic.Field(alias="latestChapterTitle")
    ] = None
    latest_chapter_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="latestChapterTime"), pydantic.Field(alias="latestChapterTime")
    ] = None
    last_check_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastCheckTime"), pydantic.Field(alias="lastCheckTime")
    ] = None
    last_check_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastCheckCount"), pydantic.Field(alias="lastCheckCount")
    ] = None
    total_chapter_num: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalChapterNum"), pydantic.Field(alias="totalChapterNum")
    ] = None
    dur_chapter_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="durChapterTitle"), pydantic.Field(alias="durChapterTitle")
    ] = None
    dur_chapter_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="durChapterIndex"), pydantic.Field(alias="durChapterIndex")
    ] = None
    dur_chapter_pos: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="durChapterPos"), pydantic.Field(alias="durChapterPos")
    ] = None
    dur_chapter_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="durChapterTime"), pydantic.Field(alias="durChapterTime")
    ] = None
    word_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="wordCount"), pydantic.Field(alias="wordCount")
    ] = None
    download_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="downloadUrls"), pydantic.Field(alias="downloadUrls")
    ] = None
    can_update: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="canUpdate"), pydantic.Field(alias="canUpdate")
    ] = None
    order: typing.Optional[int] = None
    origin_order: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="originOrder"), pydantic.Field(alias="originOrder")
    ] = None
    variable: typing.Optional[str] = None
    sync_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="syncTime"), pydantic.Field(alias="syncTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
