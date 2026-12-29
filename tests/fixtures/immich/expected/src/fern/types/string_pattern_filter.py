

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StringPatternFilter(UniversalBaseModel):
    ends_with: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endsWith"), pydantic.Field(alias="endsWith")
    ] = None
    eq: typing.Optional[str] = None
    in_: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="in"), pydantic.Field(alias="in")
    ] = None
    like: typing.Optional[str] = None
    ne: typing.Optional[str] = None
    not_in: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="notIn"), pydantic.Field(alias="notIn")
    ] = None
    not_like: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="notLike"), pydantic.Field(alias="notLike")
    ] = None
    starts_with: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startsWith"), pydantic.Field(alias="startsWith")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
