

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2UpdaterConfigResponseUpdateProvider(enum.StrEnum):
    GITHUB = "github"
    GITHUB_NIGHTLY = "github_nightly"

    def visit(self, github: typing.Callable[[], T_Result], github_nightly: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV2UpdaterConfigResponseUpdateProvider.GITHUB:
            return github()
        if self is GetApiV2UpdaterConfigResponseUpdateProvider.GITHUB_NIGHTLY:
            return github_nightly()
