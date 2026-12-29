

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invitation_object import InvitationObject
from .invitations_revoke_invitation_response_status import InvitationsRevokeInvitationResponseStatus


class InvitationsRevokeInvitationResponse(UniversalBaseModel):
    revoked: typing.Optional[bool] = None
    status: InvitationsRevokeInvitationResponseStatus
    object: InvitationObject
    id: str
    email_address: str
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    url: typing.Optional[str] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
