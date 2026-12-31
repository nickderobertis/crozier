

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goods_measurement import GoodsMeasurement
from .goods_order_item_type import GoodsOrderItemType


class GoodsOrderItem(UniversalBaseModel):
    """
    Item information.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Item ID in the UDS.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="External item identifier."),
    ] = None
    """
    External item identifier.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item name.
    """

    variant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="variantName"),
        pydantic.Field(
            alias="variantName", description="Name of the item option, if the type of this item is VARYING_ITEM."
        ),
    ] = None
    """
    Name of the item option, if the type of this item is VARYING_ITEM.
    """

    sku: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item stock number.
    """

    type: typing.Optional[GoodsOrderItemType] = pydantic.Field(default=None)
    """
    Item type.
    """

    qty: typing.Optional[int] = pydantic.Field(default=None)
    """
    Quantity.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Item price.
    """

    offer_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="offerPrice"),
        pydantic.Field(alias="offerPrice", description="Discount price."),
    ] = None
    """
    Discount price.
    """

    skip_loyalty: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipLoyalty"),
        pydantic.Field(alias="skipLoyalty", description="Don’t apply loyalty program terms."),
    ] = None
    """
    Don’t apply loyalty program terms.
    """

    measurement: typing.Optional[GoodsMeasurement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
