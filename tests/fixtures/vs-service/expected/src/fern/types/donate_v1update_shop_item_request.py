

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1item_type import DonateV1ItemType
from .donate_v1kit_entry import DonateV1KitEntry
from .donate_v1privilege import DonateV1Privilege
from .donate_v1update_shop_item_request_price import DonateV1UpdateShopItemRequestPrice
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class DonateV1UpdateShopItemRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leave empty to keep the existing image.
    """

    price: typing.Optional[DonateV1UpdateShopItemRequestPrice] = None
    is_available: typing.Optional[bool] = None
    code: typing.Optional[str] = None
    item_type: typing.Optional[DonateV1ItemType] = None
    entries: typing.Optional[typing.List[DonateV1KitEntry]] = None
    has_discount: typing.Optional[bool] = None
    discount_percent: typing.Optional[int] = None
    privileges: typing.Optional[typing.List[DonateV1Privilege]] = None
    discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = None
    discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
