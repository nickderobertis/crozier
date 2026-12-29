

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationCountryPrice(UniversalBaseModel):
    country_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(alias="currencyCode", description="ISO 4217 currency code."),
    ] = None
    """
    ISO 4217 currency code.
    """

    price: typing.Optional[str] = pydantic.Field(default=None)
    """
    Price string converted from double value in a standard currency unit, like '199.35' or '1400'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
