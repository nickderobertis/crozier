

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChannelSummary(UniversalBaseModel):
    members_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="membersCount"),
        pydantic.Field(alias="membersCount", description="Count of members in a channel"),
    ] = None
    """
    Count of members in a channel
    """

    guests_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="guestsCount"),
        pydantic.Field(alias="guestsCount", description="Count of guests in a channel"),
    ] = None
    """
    Count of guests in a channel
    """

    has_members_from_other_tenants: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMembersFromOtherTenants"),
        pydantic.Field(
            alias="hasMembersFromOtherTenants",
            description="Indicates whether external members are included on the channel",
        ),
    ] = None
    """
    Indicates whether external members are included on the channel
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    owners_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ownersCount"),
        pydantic.Field(alias="ownersCount", description="Count of owners in a channel"),
    ] = None
    """
    Count of owners in a channel
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
