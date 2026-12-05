

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_user_delete_response_object import ProjectUserDeleteResponseObject


class ProjectUserDeleteResponse(UniversalBaseModel):
    object: ProjectUserDeleteResponseObject
    id: str
    deleted: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
