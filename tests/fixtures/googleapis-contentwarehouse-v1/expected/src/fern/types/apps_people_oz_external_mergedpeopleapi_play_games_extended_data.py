

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_play_games_extended_data_achievement import (
    AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataAchievement,
)
from .apps_people_oz_external_mergedpeopleapi_play_games_extended_data_profile_visibility import (
    AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility,
)
from .apps_people_oz_external_mergedpeopleapi_product_profile_failure import (
    AppsPeopleOzExternalMergedpeopleapiProductProfileFailure,
)


class AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedData(UniversalBaseModel):
    """
    Extension data for use in Play Games Product Profile. See go/jam-games-profile.
    """

    achievements: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataAchievement]] = (
        pydantic.Field(default=None)
    )
    """
    User's top achievements that are sorted for example by rarity.
    """

    avatar_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avatarImageUrl"),
        pydantic.Field(alias="avatarImageUrl", description="The avatar image to display for the user."),
    ] = None
    """
    The avatar image to display for the user.
    """

    failure: typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductProfileFailure] = pydantic.Field(default=None)
    """
    Failure type if there is an error when fetching product profile data.
    """

    gamer_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gamerTag"),
        pydantic.Field(
            alias="gamerTag",
            description="The gamer tag set by the user. Not set if the user hasn't set a gamer tag yet.",
        ),
    ] = None
    """
    The gamer tag set by the user. Not set if the user hasn't set a gamer tag yet.
    """

    player_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="playerLevel"),
        pydantic.Field(alias="playerLevel", description="User's level."),
    ] = None
    """
    User's level.
    """

    profile_visibility: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility],
        FieldMetadata(alias="profileVisibility"),
        pydantic.Field(alias="profileVisibility", description="Specifies the visibility of the player's profile."),
    ] = None
    """
    Specifies the visibility of the player's profile.
    """

    total_friends_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalFriendsCount"),
        pydantic.Field(alias="totalFriendsCount", description="Total number of friends."),
    ] = None
    """
    Total number of friends.
    """

    total_unlocked_achievements: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalUnlockedAchievements"),
        pydantic.Field(
            alias="totalUnlockedAchievements", description="How many achievements this player has unlocked."
        ),
    ] = None
    """
    How many achievements this player has unlocked.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
