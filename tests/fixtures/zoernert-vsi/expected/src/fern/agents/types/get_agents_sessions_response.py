

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_agents_sessions_response_pagination import GetAgentsSessionsResponsePagination


class GetAgentsSessionsResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[typing.List[typing.Any]] = None
    pagination: typing.Optional[GetAgentsSessionsResponsePagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
