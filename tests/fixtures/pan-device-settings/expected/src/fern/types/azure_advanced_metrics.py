

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AzureAdvancedMetrics(UniversalBaseModel):
    """
    Azure Application Insights publishing settings for VM-Series autoscale metrics.
    """

    enable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable publishing of custom PAN-OS metrics to Azure Application Insights.
    """

    instrumentation_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Azure Application Insights instrumentation key.
    """

    update_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The publish interval, in minutes, for Azure Application Insights metrics.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
