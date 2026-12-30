

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analytics_cities_country import AnalyticsCitiesCountry


class AnalyticsCities(UniversalBaseModel):
    city: str = pydantic.Field()
    """
    The name of the city
    """

    country: AnalyticsCitiesCountry = pydantic.Field()
    """
    The 2-letter country code of the city: https://d.to/geo
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this city
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this city
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this city
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this city, in cents"),
    ]
    """
    The total amount of sales from this city, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
