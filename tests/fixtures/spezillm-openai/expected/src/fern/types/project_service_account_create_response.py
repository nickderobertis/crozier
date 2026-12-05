

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_service_account_api_key import ProjectServiceAccountApiKey
from .project_service_account_create_response_object import ProjectServiceAccountCreateResponseObject
from .project_service_account_create_response_role import ProjectServiceAccountCreateResponseRole


class ProjectServiceAccountCreateResponse(UniversalBaseModel):
    object: ProjectServiceAccountCreateResponseObject
    id: str
    name: str
    role: ProjectServiceAccountCreateResponseRole = pydantic.Field()
    """
    Service accounts can only have one role of type `member`
    """

    created_at: int
    api_key: ProjectServiceAccountApiKey

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
