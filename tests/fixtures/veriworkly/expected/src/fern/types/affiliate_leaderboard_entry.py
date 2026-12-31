

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .affiliate_leaderboard_entry_user import AffiliateLeaderboardEntryUser


class AffiliateLeaderboardEntry(UniversalBaseModel):
    rank: typing.Optional[int] = None
    earnings_cents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="earningsCents"), pydantic.Field(alias="earningsCents")
    ] = None
    commissions: typing.Optional[int] = None
    user: typing.Optional[AffiliateLeaderboardEntryUser] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
