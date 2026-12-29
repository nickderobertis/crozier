

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_roster_member import AppsPeopleOzExternalMergedpeopleapiRosterMember
from .apps_people_oz_external_mergedpeopleapi_roster_member_count import (
    AppsPeopleOzExternalMergedpeopleapiRosterMemberCount,
)


class AppsPeopleOzExternalMergedpeopleapiRosterDetails(UniversalBaseModel):
    """
    Information specific to rosters like Google Groups and Chatrooms.
    """

    abridged_roster_memberships: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRosterMember]],
        FieldMetadata(alias="abridgedRosterMemberships"),
        pydantic.Field(
            alias="abridgedRosterMemberships",
            description='Abridged / sample subset of member details of the roster. NOTE: This field is only returned if the request\'s field mask includes "person.roster_details.abridged_roster_memberships". http://cs/symbol:google.apps.cloudidentity.groups.internal.GroupSummary.abridged_memberships',
        ),
    ] = None
    """
    Abridged / sample subset of member details of the roster. NOTE: This field is only returned if the request's field mask includes "person.roster_details.abridged_roster_memberships". http://cs/symbol:google.apps.cloudidentity.groups.internal.GroupSummary.abridged_memberships
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    roster_member_count: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiRosterMemberCount],
        FieldMetadata(alias="rosterMemberCount"),
        pydantic.Field(
            alias="rosterMemberCount",
            description="Indicates the number of members and sub-rosters of the roster. Corresponds to http://cs/symbol:google.apps.cloudidentity.groups.internal.Group.direct_member_count_per_type",
        ),
    ] = None
    """
    Indicates the number of members and sub-rosters of the roster. Corresponds to http://cs/symbol:google.apps.cloudidentity.groups.internal.Group.direct_member_count_per_type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
