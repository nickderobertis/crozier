

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1transaction_amount import DonateV1TransactionAmount
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class DonateV1Transaction(UniversalBaseModel):
    id: typing.Optional[str] = None
    player_id: typing.Optional[str] = None
    amount: typing.Optional[DonateV1TransactionAmount] = None
    type: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    purchase_id: typing.Optional[str] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
