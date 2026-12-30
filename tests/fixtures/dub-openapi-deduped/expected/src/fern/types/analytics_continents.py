

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analytics_continents_continent import AnalyticsContinentsContinent


class AnalyticsContinents(UniversalBaseModel):
    continent: AnalyticsContinentsContinent = pydantic.Field()
    """
    The 2-letter ISO 3166-1 code representing the continent associated with the location of the user.
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this continent
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this continent
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this continent
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this continent, in cents"),
    ]
    """
    The total amount of sales from this continent, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
