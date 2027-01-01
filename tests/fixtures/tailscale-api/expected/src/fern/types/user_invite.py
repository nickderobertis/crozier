

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_invite_role import UserInviteRole


class UserInvite(UniversalBaseModel):
    """
    A user invite is an active invitation that lets a user join a tailnet
    with a preassigned [user role](https://tailscale.com/kb/1138/user-roles).

    Each user invite has a unique ID that is used to identify the invite
    in API calls. You can find all user invite IDs for a particular tailnet
    by [listing user invites](#tag/userinvites/get/tailnet/{tailnet}/user-invites).
    """

    id: str = pydantic.Field()
    """
    The unique identifier for the invite.
    Supply this value wherever `userInviteId` is indicated in the endpoint.
    """

    role: UserInviteRole = pydantic.Field()
    """
    The tailnet user role to assign to the invited user upon accepting the invite.
    """

    tailnet_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="tailnetId"),
        pydantic.Field(alias="tailnetId", description="The ID of the tailnet to which the user was invited."),
    ]
    """
    The ID of the tailnet to which the user was invited.
    """

    inviter_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="inviterId"),
        pydantic.Field(alias="inviterId", description="The ID of the user who created the invite."),
    ]
    """
    The ID of the user who created the invite.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email to which the invite was sent.
    If empty, the invite was not emailed to anyone,
    but the inviteUrl can be shared manually.
    """

    last_email_sent_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastEmailSentAt"),
        pydantic.Field(
            alias="lastEmailSentAt",
            description="The last time the invite was attempted to be sent to Email.\nOnly ever set if `email` is not empty.",
        ),
    ] = None
    """
    The last time the invite was attempted to be sent to Email.
    Only ever set if `email` is not empty.
    """

    invite_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inviteUrl"),
        pydantic.Field(
            alias="inviteUrl",
            description="Included when `email` is not part of the tailnet's domain,\nor when `email` is empty. It is the link to accept the invite.\n\nWhen included, anyone with this link can accept the invite.\nIt is not restricted to the person to which the invite was emailed.\n\nWhen `email` is part of the tailnet's domain (has the same @domain.com\nsuffix as the tailnet), the user can join the tailnet automatically by\nlogging in with their domain email at https://login.tailscale.com/start.\nThey'll be assigned the specified `role` upon signing in for the first\ntime.",
        ),
    ] = None
    """
    Included when `email` is not part of the tailnet's domain,
    or when `email` is empty. It is the link to accept the invite.
    
    When included, anyone with this link can accept the invite.
    It is not restricted to the person to which the invite was emailed.
    
    When `email` is part of the tailnet's domain (has the same @domain.com
    suffix as the tailnet), the user can join the tailnet automatically by
    logging in with their domain email at https://login.tailscale.com/start.
    They'll be assigned the specified `role` upon signing in for the first
    time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
