

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TagTypeEnum(enum.StrEnum):
    """
    * `NONE` - None
    * `STALE` - Stale
    * `GITHUB` - Github
    * `UNHEALTHY` - Unhealthy
    """

    NONE = "NONE"
    STALE = "STALE"
    GITHUB = "GITHUB"
    UNHEALTHY = "UNHEALTHY"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        github: typing.Callable[[], T_Result],
        unhealthy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TagTypeEnum.NONE:
            return none()
        if self is TagTypeEnum.STALE:
            return stale()
        if self is TagTypeEnum.GITHUB:
            return github()
        if self is TagTypeEnum.UNHEALTHY:
            return unhealthy()
