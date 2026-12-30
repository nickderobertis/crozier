

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_scope_membership_acl_circle_acl import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAcl,
)
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_scope_membership_acl_contact_group_acl import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclContactGroupAcl,
)


class AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAcl(UniversalBaseModel):
    """
    Used when the field is accessible to a membership that the person has.
    """

    circle: typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAcl] = None
    contact_group: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclContactGroupAcl],
        FieldMetadata(alias="contactGroup"),
        pydantic.Field(alias="contactGroup"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
