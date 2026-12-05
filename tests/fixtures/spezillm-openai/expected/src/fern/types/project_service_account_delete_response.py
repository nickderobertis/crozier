

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_service_account_delete_response_object import ProjectServiceAccountDeleteResponseObject


class ProjectServiceAccountDeleteResponse(UniversalBaseModel):
    object: ProjectServiceAccountDeleteResponseObject
    id: str
    deleted: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
