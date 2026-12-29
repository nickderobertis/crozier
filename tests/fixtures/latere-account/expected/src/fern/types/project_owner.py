

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_owner_kind import ProjectOwnerKind


class ProjectOwner(UniversalBaseModel):
    """
    The context the project belongs to, which never changes.
    """

    id: str = pydantic.Field()
    """
    The person's subject, or the organization's id.
    """

    kind: ProjectOwnerKind

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
