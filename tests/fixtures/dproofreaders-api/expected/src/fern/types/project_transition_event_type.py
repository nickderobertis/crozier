

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectTransitionEventType(enum.StrEnum):
    """
    <dl> <dt>creation</dt> <dd>Project created</dd> <dt>transition</dt> <dd>Project moves between two stages, eg P3.proj_waiting to P3.proj_avail</dd> <dt>archive</dt> <dd>Project content has been archived and is no longer directly accessible</dd> </dl>
    """

    CREATION = "creation"
    TRANSITION = "transition"
    ARCHIVE = "archive"

    def visit(
        self,
        creation: typing.Callable[[], T_Result],
        transition: typing.Callable[[], T_Result],
        archive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProjectTransitionEventType.CREATION:
            return creation()
        if self is ProjectTransitionEventType.TRANSITION:
            return transition()
        if self is ProjectTransitionEventType.ARCHIVE:
            return archive()
