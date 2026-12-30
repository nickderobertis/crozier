

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organization_settings_domains_enrollment_modes_item import OrganizationSettingsDomainsEnrollmentModesItem
from .organization_settings_object import OrganizationSettingsObject


class OrganizationSettings(UniversalBaseModel):
    object: OrganizationSettingsObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    enabled: bool
    max_allowed_memberships: int
    max_allowed_roles: typing.Optional[int] = None
    max_allowed_permissions: typing.Optional[int] = None
    creator_role: str = pydantic.Field()
    """
    The role key that a user will be assigned after creating an organization.
    """

    admin_delete_enabled: bool = pydantic.Field()
    """
    The default for whether an admin can delete an organization with the Frontend API.
    """

    domains_enabled: bool
    domains_enrollment_modes: typing.List[OrganizationSettingsDomainsEnrollmentModesItem]
    domains_default_role: str = pydantic.Field()
    """
    The role key that it will be used in order to create an organization invitation or suggestion.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
