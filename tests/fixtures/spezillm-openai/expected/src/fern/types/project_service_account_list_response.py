

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_service_account import ProjectServiceAccount
from .project_service_account_list_response_object import ProjectServiceAccountListResponseObject


class ProjectServiceAccountListResponse(UniversalBaseModel):
    object: ProjectServiceAccountListResponseObject
    data: typing.List[ProjectServiceAccount]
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
