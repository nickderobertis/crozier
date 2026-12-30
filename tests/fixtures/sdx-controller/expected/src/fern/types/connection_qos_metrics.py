

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .connection_qos_unit import ConnectionQosUnit


class ConnectionQosMetrics(UniversalBaseModel):
    min_bw: typing.Optional[ConnectionQosUnit] = None
    max_delay: typing.Optional[ConnectionQosUnit] = None
    max_number_oxps: typing.Optional[ConnectionQosUnit] = None
    bandwidth_measured: typing.Optional[float] = None
    latency_measured: typing.Optional[float] = None
    packetloss_required: typing.Optional[float] = None
    packetloss_measured: typing.Optional[float] = None
    availability_required: typing.Optional[float] = None
    availability_measured: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
