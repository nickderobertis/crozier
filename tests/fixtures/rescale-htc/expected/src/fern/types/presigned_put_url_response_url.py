

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PresignedPutUrlResponseUrl(UniversalBaseModel):
    protocol: typing.Optional[str] = None
    host: typing.Optional[str] = None
    port: typing.Optional[int] = None
    file: typing.Optional[str] = None
    authority: typing.Optional[str] = None
    ref: typing.Optional[str] = None
    hash_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="hashCode"), pydantic.Field(alias="hashCode")
    ] = None
    default_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="defaultPort"), pydantic.Field(alias="defaultPort")
    ] = None
    content: typing.Optional[typing.Any] = None
    serialized_hash_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serializedHashCode"), pydantic.Field(alias="serializedHashCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
