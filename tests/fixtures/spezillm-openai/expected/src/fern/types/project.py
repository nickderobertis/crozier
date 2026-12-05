

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_object import ProjectObject
from .project_status import ProjectStatus


class Project(UniversalBaseModel):
    """
    Represents an individual project.
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    object: ProjectObject = pydantic.Field()
    """
    The object type, which is always `organization.project`
    """

    name: str = pydantic.Field()
    """
    The name of the project. This appears in reporting.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the project was created.
    """

    archived_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) of when the project was archived or `null`.
    """

    status: ProjectStatus = pydantic.Field()
    """
    `active` or `archived`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
