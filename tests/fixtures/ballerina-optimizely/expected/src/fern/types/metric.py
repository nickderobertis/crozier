

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metric_aggregator import MetricAggregator
from .metric_field import MetricField
from .metric_scope import MetricScope
from .metric_winning_direction import MetricWinningDirection


class Metric(UniversalBaseModel):
    aggregator: typing.Optional[MetricAggregator] = pydantic.Field(default=None)
    """
    The aggregation function for the numerator of the metric. 'unique' measures the number of unique visitors/sessions that include the specified Event. 'count' measures the total number of occurrences of Event for the scope (visitor/session). 'sum' is the sum of the 'field' value
    """

    event_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID for the Event to select data from. Omitted for global metrics that are not relative to a specific Event, i.e. "overall revenue"
    """

    field: typing.Optional[MetricField] = pydantic.Field(default=None)
    """
    The field to aggregate for the numerator of the metric. Required when 'aggregator' = 'sum', otherwise omitted
    """

    scope: typing.Optional[MetricScope] = pydantic.Field(default=None)
    """
    Specifies how Events should be grouped together. Can also be thought of as the denonimator of the metric. 'session' divides by the number of sessions. "Influenced sessions", or sessions that do not contain a decision Event but carry a decision from a previous session are not included in counts for numerator or denominator. 'visitor' divides by the number of visitors. 'event' divides by the total occurrences (impressions) of the specified Event
    """

    winning_direction: typing.Optional[MetricWinningDirection] = pydantic.Field(default=None)
    """
    The winning direction of this metric
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
