

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_health_live_response_status import GetHealthLiveResponseStatus


class GetHealthLiveResponse(UniversalBaseModel):
    status: typing.Optional[GetHealthLiveResponseStatus] = None
    uptime: typing.Optional[int] = pydantic.Field(default=None)
    """
    Process uptime in seconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
