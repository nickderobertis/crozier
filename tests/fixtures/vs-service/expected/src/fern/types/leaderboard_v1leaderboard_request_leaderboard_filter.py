

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaderboardV1LeaderboardRequestLeaderboardFilter(enum.StrEnum):
    """
    Different filter for sorting values
    """

    LEADERBOARD_FILTER_DEATHS = "LEADERBOARD_FILTER_DEATHS"
    LEADERBOARD_FILTER_KILLS = "LEADERBOARD_FILTER_KILLS"
    LEADERBOARD_FILTER_ONLINE = "LEADERBOARD_FILTER_ONLINE"

    def visit(
        self,
        leaderboard_filter_deaths: typing.Callable[[], T_Result],
        leaderboard_filter_kills: typing.Callable[[], T_Result],
        leaderboard_filter_online: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_DEATHS:
            return leaderboard_filter_deaths()
        if self is LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_KILLS:
            return leaderboard_filter_kills()
        if self is LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_ONLINE:
            return leaderboard_filter_online()
