

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpComponentPresence(enum.StrEnum):
    """
    Description of the presence or absence of a component.

    The presence of some components may vary based on the power state of the sled (e.g., components that time out or appear unavailable if the sled is in A2 may become present when the sled moves to A0).
    """

    PRESENT = "present"
    NOT_PRESENT = "not_present"
    FAILED = "failed"
    UNAVAILABLE = "unavailable"
    TIMEOUT = "timeout"
    ERROR = "error"

    def visit(
        self,
        present: typing.Callable[[], T_Result],
        not_present: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpComponentPresence.PRESENT:
            return present()
        if self is SpComponentPresence.NOT_PRESENT:
            return not_present()
        if self is SpComponentPresence.FAILED:
            return failed()
        if self is SpComponentPresence.UNAVAILABLE:
            return unavailable()
        if self is SpComponentPresence.TIMEOUT:
            return timeout()
        if self is SpComponentPresence.ERROR:
            return error()
