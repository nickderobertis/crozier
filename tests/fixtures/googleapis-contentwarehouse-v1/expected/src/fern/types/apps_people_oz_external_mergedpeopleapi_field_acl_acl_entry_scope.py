

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_scope_membership_acl import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAcl,
)
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_scope_person_acl import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopePersonAcl,
)


class AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScope(UniversalBaseModel):
    all_users: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allUsers"),
        pydantic.Field(
            alias="allUsers",
            description='Indicates that the field is accessible to all users including unauthenticated users. For some fields this means "to everyone except blocked users".',
        ),
    ] = None
    """
    Indicates that the field is accessible to all users including unauthenticated users. For some fields this means "to everyone except blocked users".
    """

    domain_users: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="domainUsers"),
        pydantic.Field(
            alias="domainUsers",
            description="This is a \"synthetic\" field. In reality domains are treated as gaia- groups. This field will be 'true' when the field is ACLed to the gaia-group of the requester's domain.",
        ),
    ] = None
    """
    This is a "synthetic" field. In reality domains are treated as gaia- groups. This field will be 'true' when the field is ACLed to the gaia-group of the requester's domain.
    """

    membership: typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAcl] = None
    person: typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopePersonAcl] = pydantic.Field(
        default=None
    )
    """
    Indicates that the field is accessible to a person.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
