

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VcsProviderEnum(enum.StrEnum):
    """
    * `github` - GitHub
    """

    GITHUB = "github"

    def visit(self, github: typing.Callable[[], T_Result]) -> T_Result:
        if self is VcsProviderEnum.GITHUB:
            return github()
