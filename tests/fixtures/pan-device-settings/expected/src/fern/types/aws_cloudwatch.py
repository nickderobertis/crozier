

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwsCloudwatch(UniversalBaseModel):
    """
    AWS CloudWatch publishing settings for VM-Series autoscale metrics.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable publishing of custom PAN-OS metrics to AWS CloudWatch.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The CloudWatch namespace under which the metrics are published.
    """

    timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    The publish interval, in minutes, for AWS CloudWatch metrics.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
