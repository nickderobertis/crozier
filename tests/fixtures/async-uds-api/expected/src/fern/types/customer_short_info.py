

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .membership_tier import MembershipTier
from .participant_short_info import ParticipantShortInfo


class CustomerShortInfo(ParticipantShortInfo):
    """
    Customer information.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer UID in the UDS.
    """

    membership_tier: typing_extensions.Annotated[
        typing.Optional[MembershipTier], FieldMetadata(alias="membershipTier"), pydantic.Field(alias="membershipTier")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
