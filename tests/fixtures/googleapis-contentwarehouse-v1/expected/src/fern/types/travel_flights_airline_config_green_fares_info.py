

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_flights_airline_config_green_fares_info_bonus_miles_quantity_type import (
    TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType,
)
from .travel_flights_airline_config_green_fares_info_bonus_miles_type import (
    TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType,
)
from .travel_flights_airline_config_green_fares_info_contribution_framing import (
    TravelFlightsAirlineConfigGreenFaresInfoContributionFraming,
)


class TravelFlightsAirlineConfigGreenFaresInfo(UniversalBaseModel):
    bonus_miles_program_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bonusMilesProgramName"),
        pydantic.Field(alias="bonusMilesProgramName"),
    ] = None
    bonus_miles_quantity: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bonusMilesQuantity"), pydantic.Field(alias="bonusMilesQuantity")
    ] = None
    bonus_miles_quantity_type: typing_extensions.Annotated[
        typing.Optional[TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType],
        FieldMetadata(alias="bonusMilesQuantityType"),
        pydantic.Field(alias="bonusMilesQuantityType"),
    ] = None
    bonus_miles_type: typing_extensions.Annotated[
        typing.Optional[TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType],
        FieldMetadata(alias="bonusMilesType"),
        pydantic.Field(alias="bonusMilesType"),
    ] = None
    contribution_framing: typing_extensions.Annotated[
        typing.Optional[TravelFlightsAirlineConfigGreenFaresInfoContributionFraming],
        FieldMetadata(alias="contributionFraming"),
        pydantic.Field(alias="contributionFraming"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
