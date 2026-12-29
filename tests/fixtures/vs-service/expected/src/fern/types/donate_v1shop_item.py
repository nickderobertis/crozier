

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1item_type import DonateV1ItemType
from .donate_v1kit_entry import DonateV1KitEntry
from .donate_v1privilege import DonateV1Privilege
from .donate_v1shop_item_effective_price import DonateV1ShopItemEffectivePrice
from .donate_v1shop_item_price import DonateV1ShopItemPrice
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class DonateV1ShopItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    image_url: typing.Optional[str] = None
    price: typing.Optional[DonateV1ShopItemPrice] = None
    is_available: typing.Optional[bool] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None
    updated_at: typing.Optional[GoogleProtobufTimestamp] = None
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier used to correlate the item with in-game assets.
    """

    item_type: typing.Optional[DonateV1ItemType] = None
    entries: typing.Optional[typing.List[DonateV1KitEntry]] = None
    has_discount: typing.Optional[bool] = None
    discount_percent: typing.Optional[int] = pydantic.Field(default=None)
    """
    0..100
    """

    effective_price: typing.Optional[DonateV1ShopItemEffectivePrice] = pydantic.Field(default=None)
    """
    вычисляемое, для UI
    """

    privileges: typing.Optional[typing.List[DonateV1Privilege]] = None
    discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = pydantic.Field(default=None)
    """
    nil = открыто слева
    """

    discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = pydantic.Field(default=None)
    """
    nil = открыто справа
    """

    discount_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    вычисляемое по now(), для UI-бейджа
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
