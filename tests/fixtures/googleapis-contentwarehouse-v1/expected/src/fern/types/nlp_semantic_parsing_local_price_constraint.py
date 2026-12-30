

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalPriceConstraint(UniversalBaseModel):
    cheap: typing.Optional[bool] = None
    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(
            alias="currencyCode",
            description="The currency codes are expected to be string from the list in i18n/identifiers/currencycode.*",
        ),
    ] = None
    """
    The currency codes are expected to be string from the list in i18n/identifiers/currencycode.*
    """

    expensive: typing.Optional[bool] = None
    max_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxPrice"), pydantic.Field(alias="maxPrice")
    ] = None
    min_price: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minPrice"), pydantic.Field(alias="minPrice")
    ] = None
    moderately_priced: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="moderatelyPriced"), pydantic.Field(alias="moderatelyPriced")
    ] = None
    unspecified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The user mentioned something about price, but didn't mention a specific constraint. This is used to indicate an intent to remove all price constraints, in queries like [forget the price].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
