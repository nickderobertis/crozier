

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .money import Money


class CreatorStoreProduct(UniversalBaseModel):
    """
    The asset's creator store product information.
    """

    purchase_price: typing_extensions.Annotated[
        typing.Optional[Money],
        FieldMetadata(alias="purchasePrice"),
        pydantic.Field(alias="purchasePrice", description="The price of the asset, including the currency code."),
    ] = None
    """
    The price of the asset, including the currency code.
    """

    purchasable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the asset can be purchased in the Creator Store.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
