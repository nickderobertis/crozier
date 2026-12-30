

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodsOrderItemNew(UniversalBaseModel):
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

    qty: typing.Optional[int] = pydantic.Field(default=None)
    """
    Quantity
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Item price.
    """

    skip_loyalty: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipLoyalty"),
        pydantic.Field(alias="skipLoyalty", description="Don’t apply loyalty program terms."),
    ] = None
    """
    Don’t apply loyalty program terms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
