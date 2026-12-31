

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .affiliate_leaderboard_entry_user_affiliate_tier import AffiliateLeaderboardEntryUserAffiliateTier


class AffiliateLeaderboardEntryUser(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    username: typing.Optional[str] = None
    image: typing.Optional[str] = None
    affiliate_tier: typing_extensions.Annotated[
        typing.Optional[AffiliateLeaderboardEntryUserAffiliateTier],
        FieldMetadata(alias="affiliateTier"),
        pydantic.Field(alias="affiliateTier"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
