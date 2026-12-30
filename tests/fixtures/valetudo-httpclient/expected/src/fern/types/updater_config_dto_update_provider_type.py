

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdaterConfigDtoUpdateProviderType(enum.StrEnum):
    GITHUB = "github"
    GITHUB_NIGHTLY = "github_nightly"

    def visit(self, github: typing.Callable[[], T_Result], github_nightly: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdaterConfigDtoUpdateProviderType.GITHUB:
            return github()
        if self is UpdaterConfigDtoUpdateProviderType.GITHUB_NIGHTLY:
            return github_nightly()
