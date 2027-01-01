

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.network_flow_log import NetworkFlowLog


class ListNetworkFlowLogsResponse(UniversalBaseModel):
    """
    A structured response for all of a Tailnet's network flow logs over a period of time.
    """

    logs: typing.Optional[typing.List[NetworkFlowLog]] = pydantic.Field(default=None)
    """
    Matching log entries, ordered chronologically.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
