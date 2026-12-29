

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_ev_charging_station_speed_constraint_charging_speed import (
    NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed,
)


class NlpSemanticParsingLocalEvChargingStationSpeedConstraint(UniversalBaseModel):
    """
    There is an implicit AND relation if multiple EVCS constraint types are specified.
    """

    charging_speed: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed],
        FieldMetadata(alias="chargingSpeed"),
        pydantic.Field(alias="chargingSpeed"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
