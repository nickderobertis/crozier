

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogLineSrc(enum.StrEnum):
    """
    The step of the build that wrote the line.
    """

    FETCH = "fetch"
    BUILD = "build"
    PUBLISH = "publish"
    PLATFORM = "platform"

    def visit(
        self,
        fetch: typing.Callable[[], T_Result],
        build: typing.Callable[[], T_Result],
        publish: typing.Callable[[], T_Result],
        platform: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogLineSrc.FETCH:
            return fetch()
        if self is LogLineSrc.BUILD:
            return build()
        if self is LogLineSrc.PUBLISH:
            return publish()
        if self is LogLineSrc.PLATFORM:
            return platform()
