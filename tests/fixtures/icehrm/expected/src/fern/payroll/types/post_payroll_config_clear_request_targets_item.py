

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostPayrollConfigClearRequestTargetsItem(enum.StrEnum):
    COLUMNS = "columns"
    PAYROLLS = "payrolls"
    DESIGNS = "designs"
    GROUPS = "groups"

    def visit(
        self,
        columns: typing.Callable[[], T_Result],
        payrolls: typing.Callable[[], T_Result],
        designs: typing.Callable[[], T_Result],
        groups: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostPayrollConfigClearRequestTargetsItem.COLUMNS:
            return columns()
        if self is PostPayrollConfigClearRequestTargetsItem.PAYROLLS:
            return payrolls()
        if self is PostPayrollConfigClearRequestTargetsItem.DESIGNS:
            return designs()
        if self is PostPayrollConfigClearRequestTargetsItem.GROUPS:
            return groups()
