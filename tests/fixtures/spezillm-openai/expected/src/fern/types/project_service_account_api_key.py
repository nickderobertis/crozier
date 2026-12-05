

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_service_account_api_key_object import ProjectServiceAccountApiKeyObject


class ProjectServiceAccountApiKey(UniversalBaseModel):
    object: ProjectServiceAccountApiKeyObject = pydantic.Field()
    """
    The object type, which is always `organization.project.service_account.api_key`
    """

    value: str
    name: str
    created_at: int
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
