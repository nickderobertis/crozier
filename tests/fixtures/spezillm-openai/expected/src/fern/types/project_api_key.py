

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_api_key_object import ProjectApiKeyObject
from .project_api_key_owner import ProjectApiKeyOwner


class ProjectApiKey(UniversalBaseModel):
    """
    Represents an individual API key in a project.
    """

    object: ProjectApiKeyObject = pydantic.Field()
    """
    The object type, which is always `organization.project.api_key`
    """

    redacted_value: str = pydantic.Field()
    """
    The redacted value of the API key
    """

    name: str = pydantic.Field()
    """
    The name of the API key
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the API key was created
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    owner: ProjectApiKeyOwner

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
