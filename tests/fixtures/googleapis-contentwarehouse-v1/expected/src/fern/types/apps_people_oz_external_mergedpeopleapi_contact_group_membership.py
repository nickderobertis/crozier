

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_contact_group_membership_system_contact_group_id import (
    AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId,
)
from .apps_people_oz_external_mergedpeopleapi_delegated_group_info import (
    AppsPeopleOzExternalMergedpeopleapiDelegatedGroupInfo,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiContactGroupMembership(UniversalBaseModel):
    """
    A membership that the person has. The person can be a member of multiple circles and multiple contact-groups. A circle membership is created by adding a person to a circle by person-id or by email. A contact-group membership is created by adding a contact to a contact-group.
    """

    contact_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contactGroupId"),
        pydantic.Field(
            alias="contactGroupId",
            description="The contact-group that the person belong to. The id can be either a hex-formatted id or a camel-cased SystemContactGroup predefined group name. The id will be predefined group name iff the system_contact_group_id has a value.",
        ),
    ] = None
    """
    The contact-group that the person belong to. The id can be either a hex-formatted id or a camel-cased SystemContactGroup predefined group name. The id will be predefined group name iff the system_contact_group_id has a value.
    """

    delegated_group_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiDelegatedGroupInfo],
        FieldMetadata(alias="delegatedGroupInfo"),
        pydantic.Field(
            alias="delegatedGroupInfo",
            description="Information related to delegated group that this contact belongs to.",
        ),
    ] = None
    """
    Information related to delegated group that this contact belongs to.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    system_contact_group_id: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId],
        FieldMetadata(alias="systemContactGroupId"),
        pydantic.Field(
            alias="systemContactGroupId",
            description="This field will be populated when the membership is in a system-reserved contact-group.",
        ),
    ] = None
    """
    This field will be populated when the membership is in a system-reserved contact-group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
