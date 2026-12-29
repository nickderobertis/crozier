

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrbitalAnomalyCaseStageDto(UniversalBaseModel):
    """
    One stage of an anomaly: the three agent views plus the expected fix.
    """

    fault_name: str
    subsystem: str
    cockpit_alarm: str
    panel_observation: str
    telemetry_readout: str
    judge_expected_actions: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
