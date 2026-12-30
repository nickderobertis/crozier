

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .goods_inventory import GoodsInventory
from .goods_variant_type_offer import GoodsVariantTypeOffer


class GoodsVariantType(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Variant name.
    """

    sku: typing.Optional[str] = pydantic.Field(default=None)
    """
    Variant stock number.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Variant price.
    """

    offer: typing.Optional[GoodsVariantTypeOffer] = pydantic.Field(default=None)
    """
    Promotional information.
    """

    inventory: typing.Optional[GoodsInventory] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
