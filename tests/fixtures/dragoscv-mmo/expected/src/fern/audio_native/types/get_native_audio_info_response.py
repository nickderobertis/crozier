

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.backend_info import BackendInfo
from ...types.engine_metrics import EngineMetrics


class GetNativeAudioInfoResponse(UniversalBaseModel):
    supported: bool
    platform: str
    backends: typing.List[BackendInfo]
    running: bool
    metrics: typing.Optional[EngineMetrics] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
