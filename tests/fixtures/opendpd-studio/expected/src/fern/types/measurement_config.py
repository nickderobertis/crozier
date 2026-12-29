

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_ref import CaptureRef
from .measurement_conditions import MeasurementConditions
from .measurement_config_playback import MeasurementConfigPlayback
from .measurement_config_processing_version import MeasurementConfigProcessingVersion
from .measurement_config_source import MeasurementConfigSource


class MeasurementConfig(UniversalBaseModel):
    """
    The ``evaluate_measured`` task: which exported signal was played and what came back.
    """

    apply_run_id: str
    conditions: MeasurementConditions
    playback: typing.Optional[MeasurementConfigPlayback] = None
    played_sha256: typing.Optional[str] = None
    processing_version: typing.Optional[MeasurementConfigProcessingVersion] = None
    source: typing.Optional[MeasurementConfigSource] = None
    with_dpd: CaptureRef
    without_dpd: typing.Optional[CaptureRef] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
