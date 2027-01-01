

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_user_invites_request_body_item_role import CreateUserInvitesRequestBodyItemRole


class CreateUserInvitesRequestBodyItem(UniversalBaseModel):
    role: typing.Optional[CreateUserInvitesRequestBodyItemRole] = pydantic.Field(default=None)
    """
    Optionally specifies a user role to assign the invited user.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optionally specifies the email to send the created invite.
    If not set, the endpoint generates and returns an invite URL, but does not email it out.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
