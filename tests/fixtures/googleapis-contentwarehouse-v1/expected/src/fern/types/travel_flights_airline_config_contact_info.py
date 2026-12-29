

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .travel_flights_airline_config_contact_info_type import TravelFlightsAirlineConfigContactInfoType


class TravelFlightsAirlineConfigContactInfo(UniversalBaseModel):
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    Typically, formatted phone number.
    """

    type: typing.Optional[TravelFlightsAirlineConfigContactInfoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
