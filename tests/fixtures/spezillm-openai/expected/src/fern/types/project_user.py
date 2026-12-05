

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_user_object import ProjectUserObject
from .project_user_role import ProjectUserRole


class ProjectUser(UniversalBaseModel):
    """
    Represents an individual user in a project.
    """

    object: ProjectUserObject = pydantic.Field()
    """
    The object type, which is always `organization.project.user`
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    name: str = pydantic.Field()
    """
    The name of the user
    """

    email: str = pydantic.Field()
    """
    The email address of the user
    """

    role: ProjectUserRole = pydantic.Field()
    """
    `owner` or `member`
    """

    added_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the project was added.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
