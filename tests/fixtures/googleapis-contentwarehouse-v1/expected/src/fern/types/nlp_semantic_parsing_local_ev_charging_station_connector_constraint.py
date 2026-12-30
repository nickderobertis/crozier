

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_ev_charging_station_connector_constraint_connector_type import (
    NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType,
)


class NlpSemanticParsingLocalEvChargingStationConnectorConstraint(UniversalBaseModel):
    connector_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType],
        FieldMetadata(alias="connectorType"),
        pydantic.Field(alias="connectorType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
