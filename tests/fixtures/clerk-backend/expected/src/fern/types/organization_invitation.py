

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organization_invitation_object import OrganizationInvitationObject


class OrganizationInvitation(UniversalBaseModel):
    """
    An organization invitation
    """

    id: typing.Optional[str] = None
    object: typing.Optional[OrganizationInvitationObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    email_address: typing.Optional[str] = None
    role: typing.Optional[str] = None
    organization_id: typing.Optional[str] = None
    status: typing.Optional[str] = None
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of creation.
    """

    updated_at: typing.Optional[int] = pydantic.Field(default=None)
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
