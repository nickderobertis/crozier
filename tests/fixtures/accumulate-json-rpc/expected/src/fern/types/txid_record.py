

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .txid_record_record_type import TxidRecordRecordType
from .url import Url


class TxidRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[TxidRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    value: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
