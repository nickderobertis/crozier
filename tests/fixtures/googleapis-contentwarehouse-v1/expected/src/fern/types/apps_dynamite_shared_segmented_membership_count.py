

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_dynamite_shared_segmented_membership_count_member_type import (
    AppsDynamiteSharedSegmentedMembershipCountMemberType,
)
from .apps_dynamite_shared_segmented_membership_count_membership_state import (
    AppsDynamiteSharedSegmentedMembershipCountMembershipState,
)


class AppsDynamiteSharedSegmentedMembershipCount(UniversalBaseModel):
    """
    Contains info on membership count for member types: HUMAN_USER, APP_USER & ROSTER_MEMBER different states: INVITED, JOINED
    """

    member_type: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedSegmentedMembershipCountMemberType],
        FieldMetadata(alias="memberType"),
        pydantic.Field(alias="memberType"),
    ] = None
    membership_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="membershipCount"),
        pydantic.Field(alias="membershipCount", description="count of members with given type and state"),
    ] = None
    """
    count of members with given type and state
    """

    membership_state: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedSegmentedMembershipCountMembershipState],
        FieldMetadata(alias="membershipState"),
        pydantic.Field(alias="membershipState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
