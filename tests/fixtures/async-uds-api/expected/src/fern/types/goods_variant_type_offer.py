

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodsVariantTypeOffer(UniversalBaseModel):
    """
    Promotional information.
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
        pydantic.Field(
            alias="skipLoyalty",
            description="Flag of goods item price which cashback is not credited and to which the discount does not apply (in currency units).",
        ),
    ] = None
    """
    Flag of goods item price which cashback is not credited and to which the discount does not apply (in currency units).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
