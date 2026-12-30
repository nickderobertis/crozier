

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility(enum.StrEnum):
    """
    Specifies the visibility of the player's profile.
    """

    UNKNOWN_CLIENT_PLAYER_PROFILE_VISIBILITY = "UNKNOWN_CLIENT_PLAYER_PROFILE_VISIBILITY"
    PRIVATE_VISIBILITY = "PRIVATE_VISIBILITY"
    PUBLIC_VISIBILITY = "PUBLIC_VISIBILITY"
    FRIENDS_VISIBILITY = "FRIENDS_VISIBILITY"

    def visit(
        self,
        unknown_client_player_profile_visibility: typing.Callable[[], T_Result],
        private_visibility: typing.Callable[[], T_Result],
        public_visibility: typing.Callable[[], T_Result],
        friends_visibility: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility.UNKNOWN_CLIENT_PLAYER_PROFILE_VISIBILITY
        ):
            return unknown_client_player_profile_visibility()
        if self is AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility.PRIVATE_VISIBILITY:
            return private_visibility()
        if self is AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility.PUBLIC_VISIBILITY:
            return public_visibility()
        if self is AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedDataProfileVisibility.FRIENDS_VISIBILITY:
            return friends_visibility()
