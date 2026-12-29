

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organization import Organization
from .organization_membership_object import OrganizationMembershipObject
from .organization_membership_public_user_data import OrganizationMembershipPublicUserData


class OrganizationMembership(UniversalBaseModel):
    """
    Hello world
    """

    id: typing.Optional[str] = None
    object: typing.Optional[OrganizationMembershipObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    role: typing.Optional[str] = None
    permissions: typing.Optional[typing.List[str]] = None
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Metadata saved on the organization membership, accessible from both Frontend and Backend APIs
    """

    private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Metadata saved on the organization membership, accessible only from the Backend API
    """

    organization: typing.Optional[Organization] = None
    public_user_data: typing.Optional[OrganizationMembershipPublicUserData] = None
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
