

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseChannel(enum.StrEnum):
    """
    Release channel
    """

    STABLE = "stable"
    RELEASE_CANDIDATE = "releaseCandidate"

    def visit(
        self, stable: typing.Callable[[], T_Result], release_candidate: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ReleaseChannel.STABLE:
            return stable()
        if self is ReleaseChannel.RELEASE_CANDIDATE:
            return release_candidate()
