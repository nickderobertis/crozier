

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_flights_airline_config_contact_info import TravelFlightsAirlineConfigContactInfo


class TravelFlightsAirlineConfigCountryContactInfo(UniversalBaseModel):
    """
    Airline contact info grouped by country.
    """

    contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TravelFlightsAirlineConfigContactInfo]],
        FieldMetadata(alias="contactInfo"),
        pydantic.Field(alias="contactInfo"),
    ] = None
    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(alias="countryCode", description='Two char country code, e.g. "US"'),
    ] = None
    """
    Two char country code, e.g. "US"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
