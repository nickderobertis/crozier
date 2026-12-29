

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Chapter(UniversalBaseModel):
    url: str
    title: str
    is_volume: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isVolume"), pydantic.Field(alias="isVolume")
    ] = None
    base_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="baseUrl"), pydantic.Field(alias="baseUrl")
    ] = None
    book_url: typing_extensions.Annotated[str, FieldMetadata(alias="bookUrl"), pydantic.Field(alias="bookUrl")]
    index: int
    is_vip: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isVip"), pydantic.Field(alias="isVip")
    ] = None
    is_pay: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPay"), pydantic.Field(alias="isPay")
    ] = None
    resource_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceUrl"), pydantic.Field(alias="resourceUrl")
    ] = None
    tag: typing.Optional[str] = None
    word_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="wordCount"), pydantic.Field(alias="wordCount")
    ] = None
    variable: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
