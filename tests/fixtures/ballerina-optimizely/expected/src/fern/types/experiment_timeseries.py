

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_metric_timeseries import ExperimentMetricTimeseries
from .stats_config import StatsConfig


class ExperimentTimeseries(UniversalBaseModel):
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

    metrics: typing.Optional[typing.List[ExperimentMetricTimeseries]] = pydantic.Field(default=None)
    """
    The breakdown of Experiment results time series by metric
    """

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
