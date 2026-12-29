

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CostValues(UniversalBaseModel):
    area_mm2: typing.Optional[float] = None
    constant_bytes: typing.Optional[float] = None
    dynamic_skip_fraction: typing.Optional[float] = None
    energy_j_per_sample: typing.Optional[float] = None
    input_buffer_bytes: typing.Optional[float] = None
    latency_s: typing.Optional[float] = None
    lut_count: typing.Optional[int] = None
    mac_per_sample: typing.Optional[float] = None
    power_w: typing.Optional[float] = None
    state_bytes: typing.Optional[float] = None
    table_bytes: typing.Optional[float] = None
    table_lookups_per_sample: typing.Optional[float] = None
    throughput_samples_s: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
