

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GcpCloudwatch(UniversalBaseModel):
    """
    Google Cloud Platform Stackdriver publishing settings for VM-Series autoscale metrics.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable publishing of custom PAN-OS metrics to GCP Stackdriver.
    """

    update_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The publish interval, in minutes, for GCP Stackdriver metrics.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
