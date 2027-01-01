

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TeamSummary(UniversalBaseModel):
    members_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="membersCount"),
        pydantic.Field(alias="membersCount", description="Count of members in a team"),
    ] = None
    """
    Count of members in a team
    """

    guests_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="guestsCount"),
        pydantic.Field(alias="guestsCount", description="Count of guests in a team"),
    ] = None
    """
    Count of guests in a team
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    owners_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ownersCount"),
        pydantic.Field(alias="ownersCount", description="Count of owners in a team"),
    ] = None
    """
    Count of owners in a team
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
