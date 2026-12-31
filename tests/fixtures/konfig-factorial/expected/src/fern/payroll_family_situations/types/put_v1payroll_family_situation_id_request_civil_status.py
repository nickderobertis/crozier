

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollFamilySituationIdRequestCivilStatus(enum.StrEnum):
    SINGLE = "single"
    COHABITATING = "cohabitating"
    DIVORCED = "divorced"
    MARRIED = "married"
    UNKNOWN = "unknown"
    CIVIL_PARTNERSHIP = "civil_partnership"
    SEPARATED = "separated"
    WIDOW = "widow"
    NOT_APPLICABLE = "not_applicable"

    def visit(
        self,
        single: typing.Callable[[], T_Result],
        cohabitating: typing.Callable[[], T_Result],
        divorced: typing.Callable[[], T_Result],
        married: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        civil_partnership: typing.Callable[[], T_Result],
        separated: typing.Callable[[], T_Result],
        widow: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.SINGLE:
            return single()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.COHABITATING:
            return cohabitating()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.DIVORCED:
            return divorced()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.MARRIED:
            return married()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.UNKNOWN:
            return unknown()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.CIVIL_PARTNERSHIP:
            return civil_partnership()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.SEPARATED:
            return separated()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.WIDOW:
            return widow()
        if self is PutV1PayrollFamilySituationIdRequestCivilStatus.NOT_APPLICABLE:
            return not_applicable()
