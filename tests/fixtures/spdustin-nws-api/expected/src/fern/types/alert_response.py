

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertResponse(enum.StrEnum):
    """
    The code denoting the type of action recommended for the target audience. This corresponds to responseType in the CAP specification.
    """

    SHELTER = "Shelter"
    EVACUATE = "Evacuate"
    PREPARE = "Prepare"
    EXECUTE = "Execute"
    AVOID = "Avoid"
    MONITOR = "Monitor"
    ASSESS = "Assess"
    ALL_CLEAR = "AllClear"
    NONE = "None"

    def visit(
        self,
        shelter: typing.Callable[[], T_Result],
        evacuate: typing.Callable[[], T_Result],
        prepare: typing.Callable[[], T_Result],
        execute: typing.Callable[[], T_Result],
        avoid: typing.Callable[[], T_Result],
        monitor: typing.Callable[[], T_Result],
        assess: typing.Callable[[], T_Result],
        all_clear: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertResponse.SHELTER:
            return shelter()
        if self is AlertResponse.EVACUATE:
            return evacuate()
        if self is AlertResponse.PREPARE:
            return prepare()
        if self is AlertResponse.EXECUTE:
            return execute()
        if self is AlertResponse.AVOID:
            return avoid()
        if self is AlertResponse.MONITOR:
            return monitor()
        if self is AlertResponse.ASSESS:
            return assess()
        if self is AlertResponse.ALL_CLEAR:
            return all_clear()
        if self is AlertResponse.NONE:
            return none()
