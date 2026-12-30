

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .utilization_policy_request_time_window import UtilizationPolicyRequestTimeWindow


class UtilizationPolicyRequest(UniversalBaseModel):
    min_gpu_utilization: int = pydantic.Field()
    """
    Minimum required GPU utilization, percent. If any GPU has utilization below specified value during the whole time window, the run is terminated
    """

    time_window: UtilizationPolicyRequestTimeWindow = pydantic.Field()
    """
    The time window of metric samples taking into account to measure utilization (e.g., `30m`, `1h`). Minimum is `5m`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
