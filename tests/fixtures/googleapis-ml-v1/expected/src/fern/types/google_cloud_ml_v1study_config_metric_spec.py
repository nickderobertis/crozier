

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1study_config_metric_spec_goal import GoogleCloudMlV1StudyConfigMetricSpecGoal


class GoogleCloudMlV1StudyConfigMetricSpec(UniversalBaseModel):
    """
    Represents a metric to optimize.
    """

    goal: typing.Optional[GoogleCloudMlV1StudyConfigMetricSpecGoal] = pydantic.Field(default=None)
    """
    Required. The optimization goal of the metric.
    """

    metric: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The name of the metric.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
