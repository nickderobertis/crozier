

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_metric_conclusion import ExperimentMetricConclusion
from .experiment_metric_results_aggregator import ExperimentMetricResultsAggregator
from .experiment_metric_results_field import ExperimentMetricResultsField
from .experiment_metric_results_scope import ExperimentMetricResultsScope
from .experiment_metric_results_winning_direction import ExperimentMetricResultsWinningDirection
from .variant_results import VariantResults


class ExperimentMetricResults(UniversalBaseModel):
    """
    Results specific to an Event
    """

    aggregator: typing.Optional[ExperimentMetricResultsAggregator] = pydantic.Field(default=None)
    """
    The aggregation function for the numerator of the metric. 'unique' measures the number of unique visitors/sessions that include the specified Event. 'count' measures the total number of occurrences of Event for the scope (visitor/session). 'sum' is the sum of the 'field' value. 'exit' measures the ratio of sessions with last activation occurring on the target page to the sessions that activated the target page at least once during the session. 'bounce' measures the ratio of sessions that with first and last activation occurring on the target page to the sessions with first activation on the target page. For both 'exit' and 'bounce', the eventId must be the ID of a Page.
    """

    conclusion: typing.Optional[ExperimentMetricConclusion] = None
    event_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID for the Event to select data from. Omitted for global metrics that are not relative to a specific Event, i.e. "overall revenue"
    """

    field: typing.Optional[ExperimentMetricResultsField] = pydantic.Field(default=None)
    """
    The field to aggregate for the numerator of the metric. Required when 'aggregator' = 'sum', otherwise omitted
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Metric
    """

    results: typing.Optional[typing.Dict[str, VariantResults]] = pydantic.Field(default=None)
    """
    A map of results for each variation in the Experiment keyed by variation ID. For Personalization Campaigns, the special variant 'baseline' represents visitors that have been held back from any change in experience for the Experiment
    """

    scope: typing.Optional[ExperimentMetricResultsScope] = pydantic.Field(default=None)
    """
    Specifies how Events should be grouped together. Can also be thought of as the denonimator of the metric. 'session' divides by the number of sessions. "Influenced sessions", or sessions that do not contain a decision Event but carry a decision from a previous session are not included in counts for numerator or denominator. 'visitor' divides by the number of visitors. 'event' divides by the total occurrences (impressions) of the specified Event
    """

    winning_direction: typing.Optional[ExperimentMetricResultsWinningDirection] = pydantic.Field(default=None)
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
