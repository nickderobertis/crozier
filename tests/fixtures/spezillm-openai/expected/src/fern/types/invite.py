

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invite_object import InviteObject
from .invite_projects_item import InviteProjectsItem
from .invite_role import InviteRole
from .invite_status import InviteStatus


class Invite(UniversalBaseModel):
    """
    Represents an individual `invite` to the organization.
    """

    object: InviteObject = pydantic.Field()
    """
    The object type, which is always `organization.invite`
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    email: str = pydantic.Field()
    """
    The email address of the individual to whom the invite was sent
    """

    role: InviteRole = pydantic.Field()
    """
    `owner` or `reader`
    """

    status: InviteStatus = pydantic.Field()
    """
    `accepted`,`expired`, or `pending`
    """

    invited_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the invite was sent.
    """

    expires_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the invite expires.
    """

    accepted_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) of when the invite was accepted.
    """

    projects: typing.Optional[typing.List[InviteProjectsItem]] = pydantic.Field(default=None)
    """
    The projects that were granted membership upon acceptance of the invite.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
