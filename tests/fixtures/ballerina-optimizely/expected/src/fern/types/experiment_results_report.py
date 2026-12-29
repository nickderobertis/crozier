

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_results_report_inferred_outcome import ExperimentResultsReportInferredOutcome


class ExperimentResultsReport(UniversalBaseModel):
    end_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    End of the time interval (exclusive) used to generate the report. The time is formatted in ISO 8601.
    """

    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Experiment for which the report is to be generated.
    """

    inferred_outcome: typing.Optional[ExperimentResultsReportInferredOutcome] = pydantic.Field(default=None)
    """
    Outcome of the experiment as inferred by the Optimizely system upon the evaluation of variations that may or may not have reached statistical significance.
    """

    start_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start of the time interval (inclusive) used to generate the reports. The time is formatted in ISO 8601.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
