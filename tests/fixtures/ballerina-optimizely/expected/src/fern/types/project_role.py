

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_role_invitation_status import ProjectRoleInvitationStatus
from .project_role_role import ProjectRoleRole


class ProjectRole(UniversalBaseModel):
    invitation_status: typing.Optional[ProjectRoleInvitationStatus] = None
    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Project
    """

    role: typing.Optional[ProjectRoleRole] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
