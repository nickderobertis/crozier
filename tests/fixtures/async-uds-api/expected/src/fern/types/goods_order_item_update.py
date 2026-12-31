

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodsOrderItemUpdate(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Item ID in the UDS.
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
    Quantity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
