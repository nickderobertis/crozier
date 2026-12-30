

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrganizationInvitationsBulkCreateAndSendRequestItem(UniversalBaseModel):
    email_address: str = pydantic.Field()
    """
    The email address of the new member that is going to be invited to the organization
    """

    inviter_user_id: str = pydantic.Field()
    """
    The ID of the user that invites the new member to the organization.
    Must be an administrator in the organization.
    """

    role: str = pydantic.Field()
    """
    The role of the new member in the organization.
    """

    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Metadata saved on the organization invitation, read-only from the Frontend API and fully accessible (read/write) from the Backend API.
    """

    private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Metadata saved on the organization invitation, fully accessible (read/write) from the Backend API but not visible from the Frontend API.
    """

    redirect_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional URL that the invitee will be redirected to once they accept the invitation by clicking the join link in the invitation email.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
