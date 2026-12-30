

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GpuCreditLedgerEntryKind(enum.StrEnum):
    MONTHLY_GRANT = "monthly_grant"
    ALLOWANCE_ADJUSTMENT = "allowance_adjustment"
    USAGE = "usage"
    ADMIN_ADJUSTMENT = "admin_adjustment"
    REVERSAL = "reversal"
    MIGRATION_ADJUSTMENT = "migration_adjustment"

    def visit(
        self,
        monthly_grant: typing.Callable[[], T_Result],
        allowance_adjustment: typing.Callable[[], T_Result],
        usage: typing.Callable[[], T_Result],
        admin_adjustment: typing.Callable[[], T_Result],
        reversal: typing.Callable[[], T_Result],
        migration_adjustment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GpuCreditLedgerEntryKind.MONTHLY_GRANT:
            return monthly_grant()
        if self is GpuCreditLedgerEntryKind.ALLOWANCE_ADJUSTMENT:
            return allowance_adjustment()
        if self is GpuCreditLedgerEntryKind.USAGE:
            return usage()
        if self is GpuCreditLedgerEntryKind.ADMIN_ADJUSTMENT:
            return admin_adjustment()
        if self is GpuCreditLedgerEntryKind.REVERSAL:
            return reversal()
        if self is GpuCreditLedgerEntryKind.MIGRATION_ADJUSTMENT:
            return migration_adjustment()
