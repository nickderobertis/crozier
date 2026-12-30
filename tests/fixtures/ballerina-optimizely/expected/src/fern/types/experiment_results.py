

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_metric_results import ExperimentMetricResults
from .experiment_variation_reach import ExperimentVariationReach
from .stats_config import StatsConfig


class ExperimentResults(UniversalBaseModel):
    confidence_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers.
    """

    end_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    End of the time interval (exclusive) used to calculated the results. The time is formatted in ISO 8601.
    """

    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Experiment
    """

    metrics: typing.Optional[typing.List[ExperimentMetricResults]] = pydantic.Field(default=None)
    """
    The breakdown of Experiment results by metric. ExperimentMetricResults object ordering in the array is consistent with the order that metrics are attached to the Experiment in the Optimizely UI and REST API (i.e. index 0 is the primary metric, indices 1-4 are secondary metrics, indices 5+ are monitoring metrics). See here for an explantion of the impact of metric ordering on results calculations.
    """

    reach: typing.Optional[ExperimentVariationReach] = None
    start_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start of the time interval (inclusive) used to calculate the results. The time is formatted in ISO 8601.
    """

    stats_config: typing.Optional[StatsConfig] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
