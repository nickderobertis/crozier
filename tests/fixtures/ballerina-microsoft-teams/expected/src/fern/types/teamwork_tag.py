

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .teamwork_tag_tag_type import TeamworkTagTagType


class TeamworkTag(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName", description="The name of the tag as it appears to the user in Microsoft Teams"
        ),
    ] = None
    """
    The name of the tag as it appears to the user in Microsoft Teams
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    member_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="memberCount"),
        pydantic.Field(alias="memberCount", description="The number of users assigned to the tag"),
    ] = None
    """
    The number of users assigned to the tag
    """

    team_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="teamId"),
        pydantic.Field(alias="teamId", description="ID of the team in which the tag is defined"),
    ] = None
    """
    ID of the team in which the tag is defined
    """

    tag_type: typing_extensions.Annotated[
        typing.Optional[TeamworkTagTagType],
        FieldMetadata(alias="tagType"),
        pydantic.Field(alias="tagType", description="The type of the tag. Default is standard"),
    ] = None
    """
    The type of the tag. Default is standard
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
