

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodsInventory(UniversalBaseModel):
    """
    Item quantity in stock.
    """

    in_stock: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="inStock"),
        pydantic.Field(
            alias="inStock", description='Item quantity in stock. The "null" value means unlimited quantity.'
        ),
    ] = None
    """
    Item quantity in stock. The "null" value means unlimited quantity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
