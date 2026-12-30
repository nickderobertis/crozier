

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analytics_countries_city import AnalyticsCountriesCity
from .analytics_countries_country import AnalyticsCountriesCountry


class AnalyticsCountries(UniversalBaseModel):
    country: AnalyticsCountriesCountry = pydantic.Field()
    """
    The 2-letter ISO 3166-1 country code for the country associated with the location of the user. Learn more: https://d.to/geo
    """

    city: AnalyticsCountriesCity
    clicks: float = pydantic.Field()
    """
    The number of clicks from this country
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this country
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this country
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this country, in cents"),
    ]
    """
    The total amount of sales from this country, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
