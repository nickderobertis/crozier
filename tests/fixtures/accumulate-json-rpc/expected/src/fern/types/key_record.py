

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_record_entry import KeyRecordEntry
from .key_record_record_type import KeyRecordRecordType
from .url import Url


class KeyRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[KeyRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    authority: typing.Optional[Url] = None
    signer: typing.Optional[Url] = None
    version: typing.Optional[int] = None
    index: typing.Optional[int] = None
    entry: typing.Optional[KeyRecordEntry] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
