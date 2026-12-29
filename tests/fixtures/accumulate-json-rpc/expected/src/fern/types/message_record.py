

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .message import Message
from .message_record_cause import MessageRecordCause
from .message_record_produced import MessageRecordProduced
from .message_record_record_type import MessageRecordRecordType
from .receipt import Receipt
from .status_code import StatusCode
from .url import Url


class MessageRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[MessageRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    id: typing.Optional[Url] = None
    message: typing.Optional[Message] = None
    status: typing.Optional[StatusCode] = None
    status_no: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="statusNo"), pydantic.Field(alias="statusNo")
    ] = None
    error: typing.Optional["Error"] = None
    result: typing.Optional[typing.Dict[str, typing.Any]] = None
    received: typing.Optional[float] = None
    produced: typing.Optional[MessageRecordProduced] = None
    cause: typing.Optional[MessageRecordCause] = None
    pending: typing.Optional["MessageRecordPending"] = None
    historical: typing.Optional[bool] = None
    sequence: typing.Optional[typing.Dict[str, typing.Any]] = None
    source_receipt: typing_extensions.Annotated[
        typing.Optional[Receipt], FieldMetadata(alias="sourceReceipt"), pydantic.Field(alias="sourceReceipt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .error import Error
from .message_record_pending import MessageRecordPending
from .signature_set_record import SignatureSetRecord
from .signature_set_record_signatures import SignatureSetRecordSignatures

update_forward_refs(
    MessageRecord,
    Error=Error,
    MessageRecordPending=MessageRecordPending,
    SignatureSetRecord=SignatureSetRecord,
    SignatureSetRecordSignatures=SignatureSetRecordSignatures,
)
