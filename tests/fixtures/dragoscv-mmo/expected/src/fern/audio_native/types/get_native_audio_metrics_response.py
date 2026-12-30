

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.dsp_status import DspStatus
from ...types.engine_metrics import EngineMetrics
from ...types.pitch_info import PitchInfo


class GetNativeAudioMetricsResponse(UniversalBaseModel):
    running: bool
    metrics: EngineMetrics
    status: typing.Optional[DspStatus] = None
    last_pitch: typing_extensions.Annotated[
        typing.Optional[PitchInfo], FieldMetadata(alias="lastPitch"), pydantic.Field(alias="lastPitch")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
