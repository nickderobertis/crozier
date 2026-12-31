

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollFamilySituationRequestCivilStatus(enum.StrEnum):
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
        if self is PostV1PayrollFamilySituationRequestCivilStatus.SINGLE:
            return single()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.COHABITATING:
            return cohabitating()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.DIVORCED:
            return divorced()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.MARRIED:
            return married()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.UNKNOWN:
            return unknown()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.CIVIL_PARTNERSHIP:
            return civil_partnership()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.SEPARATED:
            return separated()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.WIDOW:
            return widow()
        if self is PostV1PayrollFamilySituationRequestCivilStatus.NOT_APPLICABLE:
            return not_applicable()
