

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scaling_spec_request_metric import ScalingSpecRequestMetric


class ScalingSpecRequest(UniversalBaseModel):
    metric: ScalingSpecRequestMetric = pydantic.Field()
    """
    The target metric to track. Currently, the only supported value is `rps` (meaning requests per second)
    """

    target: float = pydantic.Field()
    """
    The target value of the metric. The number of replicas is calculated based on this number and automatically adjusts (scales up or down) as this metric changes
    """

    window: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time window used to calculate requests per second. Allowed values: `30s`, `60s`, `300s`. Defaults to `60s`
    """

    scale_up_delay: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minimum time, in seconds, between a scaling event and the next scale-up decision. Used to prevent overly frequent scaling
    """

    scale_down_delay: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minimum time, in seconds, between a scaling event and the next scale-down decision. Used to prevent overly frequent scaling
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
