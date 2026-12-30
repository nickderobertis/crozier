

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2UpdaterConfigRequestUpdateProvider(enum.StrEnum):
    GITHUB = "github"
    GITHUB_NIGHTLY = "github_nightly"

    def visit(self, github: typing.Callable[[], T_Result], github_nightly: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2UpdaterConfigRequestUpdateProvider.GITHUB:
            return github()
        if self is PutApiV2UpdaterConfigRequestUpdateProvider.GITHUB_NIGHTLY:
            return github_nightly()
