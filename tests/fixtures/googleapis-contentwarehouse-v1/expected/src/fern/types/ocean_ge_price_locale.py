

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_ge_money import OceanGeMoney


class OceanGePriceLocale(UniversalBaseModel):
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two character ISO country code
    """

    offer_price: typing_extensions.Annotated[
        typing.Optional[OceanGeMoney],
        FieldMetadata(alias="offerPrice"),
        pydantic.Field(alias="offerPrice", description="Price used for sale by the OFE"),
    ] = None
    """
    Price used for sale by the OFE
    """

    on_sale_time_secs: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="onSaleTimeSecs"),
        pydantic.Field(
            alias="onSaleTimeSecs",
            description="The time (in secs from epoch) the content goes on sale (only set when the book is not already sellable at the time of indexing).",
        ),
    ] = None
    """
    The time (in secs from epoch) the content goes on sale (only set when the book is not already sellable at the time of indexing).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
