

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_service_account_object import ProjectServiceAccountObject
from .project_service_account_role import ProjectServiceAccountRole


class ProjectServiceAccount(UniversalBaseModel):
    """
    Represents an individual service account in a project.
    """

    object: ProjectServiceAccountObject = pydantic.Field()
    """
    The object type, which is always `organization.project.service_account`
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    name: str = pydantic.Field()
    """
    The name of the service account
    """

    role: ProjectServiceAccountRole = pydantic.Field()
    """
    `owner` or `member`
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the service account was created
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
