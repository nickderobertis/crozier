

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1metric_spec_name import GoogleCloudMlV1MetricSpecName


class GoogleCloudMlV1MetricSpec(UniversalBaseModel):
    """
    MetricSpec contains the specifications to use to calculate the desired nodes count when autoscaling is enabled.
    """

    name: typing.Optional[GoogleCloudMlV1MetricSpecName] = pydantic.Field(default=None)
    """
    metric name.
    """

    target: typing.Optional[int] = pydantic.Field(default=None)
    """
    Target specifies the target value for the given metric; once real metric deviates from the threshold by a certain percentage, the node count changes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
