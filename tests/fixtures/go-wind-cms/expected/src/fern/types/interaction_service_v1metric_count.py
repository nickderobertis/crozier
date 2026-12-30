

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .interaction_service_v1metric_count_metric import InteractionServiceV1MetricCountMetric


class InteractionServiceV1MetricCount(UniversalBaseModel):
    """
    单个 (target, metric) 的计数条目。用于 GetCountsResponse 的内层结构。
     注意：proto3 不允许枚举类型作 map key，故内层用 repeated MetricCount 而非 map<CounterMetric,int64>。
    """

    metric: typing.Optional[InteractionServiceV1MetricCountMetric] = None
    count: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
