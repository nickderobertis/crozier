

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_rate_limit import ProjectRateLimit
from .project_rate_limit_list_response_object import ProjectRateLimitListResponseObject


class ProjectRateLimitListResponse(UniversalBaseModel):
    object: ProjectRateLimitListResponseObject
    data: typing.List[ProjectRateLimit]
    first_id: str
    last_id: str
    has_more: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
