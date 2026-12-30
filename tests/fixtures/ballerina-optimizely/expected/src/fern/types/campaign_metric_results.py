

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .campaign_metric_results_aggregator import CampaignMetricResultsAggregator
from .campaign_metric_results_field import CampaignMetricResultsField
from .campaign_metric_results_scope import CampaignMetricResultsScope
from .campaign_metric_results_winning_direction import CampaignMetricResultsWinningDirection
from .variant_results import VariantResults


class CampaignMetricResults(UniversalBaseModel):
    """
    Results specific to an Event
    """

    aggregator: typing.Optional[CampaignMetricResultsAggregator] = pydantic.Field(default=None)
    """
    The aggregation function for the numerator of the metric. 'unique' measures the number of unique visitors/sessions that include the specified Event. 'count' measures the total number of occurrences of Event for the scope (visitor/session). 'sum' is the sum of the 'field' value
    """

    event_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID for the Event to select data from. Omitted for global metrics that are not relative to a specific Event, i.e. "overall revenue"
    """

    field: typing.Optional[CampaignMetricResultsField] = pydantic.Field(default=None)
    """
    The field to aggregate for the numerator of the metric. Required when 'aggregator' = 'sum', otherwise omitted
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Metric
    """

    results: typing.Optional[typing.Dict[str, VariantResults]] = pydantic.Field(default=None)
    """
    A map of results for the variants affected by the Campaign. Variants may represent aggregated results scoped to the Campaign and/or individual Experiment results scoped to just that Experiment. The special variant 'baseline' represents visitors that have been held back from any change in experience across all Experiments in the Campaign. The special variant 'campaign' represents the aggregated effect of all Experiments included in the Campaign.
    """

    scope: typing.Optional[CampaignMetricResultsScope] = pydantic.Field(default=None)
    """
    Specifies how Events should be grouped together. Can also be thought of as the denonimator of the metric. 'session' divides by the number of sessions. "Influenced sessions", or sessions that do not contain a decision Event but carry a decision from a previous session are not included in counts for numerator or denominator. 'visitor' divides by the number of visitors. 'event' divides by the total occurrences (impressions) of the specified Event
    """

    winning_direction: typing.Optional[CampaignMetricResultsWinningDirection] = pydantic.Field(default=None)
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
