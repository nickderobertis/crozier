

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_flights_airline_config_contact_info import TravelFlightsAirlineConfigContactInfo


class TravelFlightsAirlineConfigLocalizedContactInfo(UniversalBaseModel):
    """
    Airline contact info grouped by language. The language locale subcode will determine the country.
    """

    contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TravelFlightsAirlineConfigContactInfo]],
        FieldMetadata(alias="contactInfo"),
        pydantic.Field(alias="contactInfo"),
    ] = None
    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    IETF BCP-47, e.g. "en" or "zh-HK-Hant"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
