

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .record_range_record_type import RecordRangeRecordType


class SignatureSetRecordSignatures(UniversalBaseModel):
    records: typing.Optional[typing.List["MessageRecord"]] = None
    record_type: typing_extensions.Annotated[
        typing.Optional[RecordRangeRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    start: typing.Optional[int] = None
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .message_record import MessageRecord
from .message_record_pending import MessageRecordPending
from .signature_set_record import SignatureSetRecord

update_forward_refs(
    SignatureSetRecordSignatures,
    MessageRecord=MessageRecord,
    MessageRecordPending=MessageRecordPending,
    SignatureSetRecord=SignatureSetRecord,
)
