

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_roster_member_member_type import (
    AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType,
)


class AppsPeopleOzExternalMergedpeopleapiRosterMember(UniversalBaseModel):
    """
    Represents details of a member of a roster. Used in RosterDetails. Corresponds to http://cs/symbol:google.apps.cloudidentity.groups.internal.Membership
    """

    member_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType],
        FieldMetadata(alias="memberType"),
        pydantic.Field(alias="memberType", description="Type of the member."),
    ] = None
    """
    Type of the member.
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personId"),
        pydantic.Field(alias="personId", description="Focus-Obfuscated Gaia Id of the member."),
    ] = None
    """
    Focus-Obfuscated Gaia Id of the member.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
