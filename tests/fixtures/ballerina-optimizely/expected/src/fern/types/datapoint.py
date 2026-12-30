

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .datapoint_lift_status import DatapointLiftStatus


class Datapoint(UniversalBaseModel):
    """
    A value with statistical context
    """

    confidence_interval: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    The confidence interval measures the uncertainty around improvement. It starts out wide and shrinks as more data comes in. Significance means that the confidence interval is completely above or completely below 0. If the result is significant and positive, the confidence interval will be above 0. If the result is significant and negative, confidence interval will be below 0. If the result is inconclusive, confidence interval includes 0
    """

    confidence_interval_scaled: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    The confidence interval with bounds that are scaled by the baseline conversion rate.
    """

    end_of_epoch: typing.Optional[bool] = pydantic.Field(default=None)
    """
    End of epoch
    """

    is_most_conclusive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates that this is the best performing variant for this metric. Also referred to as the 'Winner'
    """

    is_significant: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if significance is above your confidence threshold
    """

    lift_status: typing.Optional[DatapointLiftStatus] = pydantic.Field(default=None)
    """
    Indicates whether a variation is doing better/worse than the baseline after taking the metric's winning direction into account.
    """

    significance: typing.Optional[float] = pydantic.Field(default=None)
    """
    The likelihood that the observed difference in conversion rate is not due to chance
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The estimated improvement for this variant compared to the baseline
    """

    value_scaled: typing.Optional[float] = pydantic.Field(default=None)
    """
    The estimated improvement scaled by the baseline conversion rate.
    """

    visitors_remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of estimated visitors remaining before result becomes statistically significant. A value of 9223372036854775807 means the value is not available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
