

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_price_range_proto_units import GeostorePriceRangeProtoUnits


class GeostorePriceRangeProto(UniversalBaseModel):
    """
    This message represents a price range of an attribute. The meaning of the price bounds is domain specific. But mainly they are soft bounds for a normal usage. E.g. "restaurant prices" are subject to an higher level of "soft" bounds than "museum admission price"
    """

    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    Currency code for the price range: a valid currency code from i18n/identifiers/currencycode.h. Lower and upper price are both assumed to use the same currency.
    """

    lower_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lowerPrice"),
        pydantic.Field(
            alias="lowerPrice",
            description="This message allows unbounded price ranges. e.g. Lower_price is undefined. At least one of the two prices must be set for the price range to be meaningful.",
        ),
    ] = None
    """
    This message allows unbounded price ranges. e.g. Lower_price is undefined. At least one of the two prices must be set for the price range to be meaningful.
    """

    units: typing.Optional[GeostorePriceRangeProtoUnits] = pydantic.Field(default=None)
    """
    clang-format on
    """

    upper_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="upperPrice"), pydantic.Field(alias="upperPrice")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
