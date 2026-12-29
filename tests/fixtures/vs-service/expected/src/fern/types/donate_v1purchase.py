

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1purchase_base_price import DonateV1PurchaseBasePrice
from .donate_v1purchase_price_paid import DonateV1PurchasePricePaid
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class DonateV1Purchase(UniversalBaseModel):
    id: typing.Optional[str] = None
    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    item_id: typing.Optional[str] = None
    item_name: typing.Optional[str] = None
    price_paid: typing.Optional[DonateV1PurchasePricePaid] = None
    status: typing.Optional[str] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None
    refunded_at: typing.Optional[GoogleProtobufTimestamp] = None
    issued_at: typing.Optional[GoogleProtobufTimestamp] = None
    issued_by: typing.Optional[str] = None
    base_price: typing.Optional[DonateV1PurchaseBasePrice] = None
    discount_percent: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
