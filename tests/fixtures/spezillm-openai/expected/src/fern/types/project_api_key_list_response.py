

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_api_key import ProjectApiKey
from .project_api_key_list_response_object import ProjectApiKeyListResponseObject


class ProjectApiKeyListResponse(UniversalBaseModel):
    object: ProjectApiKeyListResponseObject
    data: typing.List[ProjectApiKey]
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
