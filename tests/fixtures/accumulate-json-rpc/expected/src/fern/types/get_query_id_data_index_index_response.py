

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .chain_entry_record_record_type import ChainEntryRecordRecordType
from .chain_type import ChainType
from .hash import Hash
from .receipt import Receipt
from .url import Url


class GetQueryIdDataIndexIndexResponse(UniversalBaseModel):
    value: typing.Optional["MessageRecord"] = None
    record_type: typing_extensions.Annotated[
        typing.Optional[ChainEntryRecordRecordType],
        FieldMetadata(alias="recordType"),
        pydantic.Field(alias="recordType"),
    ] = None
    account: typing.Optional[Url] = None
    name: typing.Optional[str] = None
    type: typing.Optional[ChainType] = None
    index: typing.Optional[int] = None
    entry: typing.Optional[Hash] = None
    receipt: typing.Optional[Receipt] = None
    state: typing.Optional[typing.List[Hash]] = None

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
from .signature_set_record_signatures import SignatureSetRecordSignatures

update_forward_refs(
    GetQueryIdDataIndexIndexResponse,
    MessageRecord=MessageRecord,
    MessageRecordPending=MessageRecordPending,
    SignatureSetRecord=SignatureSetRecord,
    SignatureSetRecordSignatures=SignatureSetRecordSignatures,
)
