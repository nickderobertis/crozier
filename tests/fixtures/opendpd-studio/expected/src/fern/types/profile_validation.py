

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProfileValidation(enum.StrEnum):
    """
    How a profile's numbers have been checked. The GUI offers only profiles past ``pending_cross_validation``;
    the CLI and the API compute every profile and say which status it has.
    """

    GOLDEN = "golden"
    ANALYTIC = "analytic"
    PENDING_CROSS_VALIDATION = "pending_cross_validation"
    CROSS_VALIDATED = "cross_validated"

    def visit(
        self,
        golden: typing.Callable[[], T_Result],
        analytic: typing.Callable[[], T_Result],
        pending_cross_validation: typing.Callable[[], T_Result],
        cross_validated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProfileValidation.GOLDEN:
            return golden()
        if self is ProfileValidation.ANALYTIC:
            return analytic()
        if self is ProfileValidation.PENDING_CROSS_VALIDATION:
            return pending_cross_validation()
        if self is ProfileValidation.CROSS_VALIDATED:
            return cross_validated()
