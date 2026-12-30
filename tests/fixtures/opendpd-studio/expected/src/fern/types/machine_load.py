

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_load import GpuLoad


class MachineLoad(UniversalBaseModel):
    cpu_percent: typing.Optional[float] = None
    gpu: typing.Optional[GpuLoad] = None
    memory_percent: typing.Optional[float] = None
    memory_total_bytes: typing.Optional[int] = None
    memory_used_bytes: typing.Optional[int] = None
    sampled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
