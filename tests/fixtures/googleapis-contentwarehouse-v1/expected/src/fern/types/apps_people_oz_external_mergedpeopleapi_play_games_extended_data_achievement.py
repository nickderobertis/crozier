

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataAchievement(UniversalBaseModel):
    """
    Details of an achievement that the user has unlocked.
    """

    achievement_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="achievementName"),
        pydantic.Field(alias="achievementName", description="The name of the achievement."),
    ] = None
    """
    The name of the achievement.
    """

    achievement_unlocked_icon_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="achievementUnlockedIconUrl"),
        pydantic.Field(
            alias="achievementUnlockedIconUrl",
            description="The achievement icon url shown to the user if it is unlocked.",
        ),
    ] = None
    """
    The achievement icon url shown to the user if it is unlocked.
    """

    rarity_percentage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rarityPercentage"),
        pydantic.Field(
            alias="rarityPercentage",
            description="Rarity of unlocking this achievement (3% of players unlocked would be 3)",
        ),
    ] = None
    """
    Rarity of unlocking this achievement (3% of players unlocked would be 3)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
