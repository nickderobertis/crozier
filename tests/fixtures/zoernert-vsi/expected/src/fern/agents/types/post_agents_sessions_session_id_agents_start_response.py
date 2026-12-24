

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_agents_sessions_session_id_agents_start_response_data import (
    PostAgentsSessionsSessionIdAgentsStartResponseData,
)


class PostAgentsSessionsSessionIdAgentsStartResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[PostAgentsSessionsSessionIdAgentsStartResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
