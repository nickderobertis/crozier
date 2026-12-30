

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FamilySituationCivilStatus(enum.StrEnum):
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
        if self is FamilySituationCivilStatus.SINGLE:
            return single()
        if self is FamilySituationCivilStatus.COHABITATING:
            return cohabitating()
        if self is FamilySituationCivilStatus.DIVORCED:
            return divorced()
        if self is FamilySituationCivilStatus.MARRIED:
            return married()
        if self is FamilySituationCivilStatus.UNKNOWN:
            return unknown()
        if self is FamilySituationCivilStatus.CIVIL_PARTNERSHIP:
            return civil_partnership()
        if self is FamilySituationCivilStatus.SEPARATED:
            return separated()
        if self is FamilySituationCivilStatus.WIDOW:
            return widow()
        if self is FamilySituationCivilStatus.NOT_APPLICABLE:
            return not_applicable()
