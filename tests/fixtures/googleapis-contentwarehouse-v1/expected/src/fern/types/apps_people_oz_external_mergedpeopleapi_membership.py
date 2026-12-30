

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_membership_system_contact_group_id import (
    AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiMembership(UniversalBaseModel):
    """
    A membership that the person has. The person can be a member of multiple circles and multiple contact-groups. A circle membership is created by adding a person to a circle by person-id or by email. A contact-group membership is created by adding a contact to a contact-group.
    """

    circle_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="circleId"),
        pydantic.Field(alias="circleId", description="A circle that the person belongs to."),
    ] = None
    """
    A circle that the person belongs to.
    """

    contact_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contactGroupId"),
        pydantic.Field(
            alias="contactGroupId",
            description="A contact-group that the person belong to. The id can be either a hex-formatted id or a camel-cased SystemContactGroup predefined group name. The id will be predefined group name iff the system_contact_group_id has a value.",
        ),
    ] = None
    """
    A contact-group that the person belong to. The id can be either a hex-formatted id or a camel-cased SystemContactGroup predefined group name. The id will be predefined group name iff the system_contact_group_id has a value.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = pydantic.Field(default=None)
    """
    The metadata field can be used to determine which container generated the membership. For example, when the membership has a contact_group_id, the metadata.container will be CONTACT and the container_id will be the contact Id.
    """

    system_contact_group_id: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId],
        FieldMetadata(alias="systemContactGroupId"),
        pydantic.Field(
            alias="systemContactGroupId",
            description="The membership has a contact_group_id, this field will be populated when the membership is in a system-reserved contact-group.",
        ),
    ] = None
    """
    The membership has a contact_group_id, this field will be populated when the membership is in a system-reserved contact-group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
