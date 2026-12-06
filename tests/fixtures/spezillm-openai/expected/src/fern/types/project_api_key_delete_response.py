

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_api_key_delete_response_object import ProjectApiKeyDeleteResponseObject


class ProjectApiKeyDeleteResponse(UniversalBaseModel):
    object: ProjectApiKeyDeleteResponseObject
    id: str
    deleted: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
