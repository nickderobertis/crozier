

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskConditionOptionStatesValue(enum.StrEnum):
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    ANY = "ANY"
    OK = "OK"
    NOK = "NOK"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        ok: typing.Callable[[], T_Result],
        nok: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskConditionOptionStatesValue.SUCCESS:
            return success()
        if self is TaskConditionOptionStatesValue.ERROR:
            return error()
        if self is TaskConditionOptionStatesValue.ANY:
            return any()
        if self is TaskConditionOptionStatesValue.OK:
            return ok()
        if self is TaskConditionOptionStatesValue.NOK:
            return nok()
