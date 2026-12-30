

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .account import Account
from .signature_set_record_record_type import SignatureSetRecordRecordType


class SignatureSetRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[SignatureSetRecordRecordType],
        FieldMetadata(alias="recordType"),
        pydantic.Field(alias="recordType"),
    ] = None
    account: typing.Optional[Account] = None
    signatures: typing.Optional["SignatureSetRecordSignatures"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .message_record import MessageRecord
from .message_record_pending import MessageRecordPending
from .signature_set_record_signatures import SignatureSetRecordSignatures

update_forward_refs(
    SignatureSetRecord,
    MessageRecord=MessageRecord,
    MessageRecordPending=MessageRecordPending,
    SignatureSetRecordSignatures=SignatureSetRecordSignatures,
)
