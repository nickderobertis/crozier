

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bytes import Bytes
from .url import Url


class KeyRecordEntry(UniversalBaseModel):
    public_key_hash: typing_extensions.Annotated[
        typing.Optional[Bytes], FieldMetadata(alias="publicKeyHash"), pydantic.Field(alias="publicKeyHash")
    ] = None
    last_used_on: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastUsedOn"), pydantic.Field(alias="lastUsedOn")
    ] = None
    delegate: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
