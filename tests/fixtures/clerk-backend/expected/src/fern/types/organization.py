

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organization_object import OrganizationObject


class Organization(UniversalBaseModel):
    object: OrganizationObject
    id: str
    name: str
    slug: str
    members_count: typing.Optional[int] = None
    max_allowed_memberships: int
    admin_delete_enabled: typing.Optional[bool] = None
    public_metadata: typing.Dict[str, typing.Any]
    private_metadata: typing.Dict[str, typing.Any]
    created_by: typing.Optional[str] = None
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
