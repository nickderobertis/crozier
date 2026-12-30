

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvaluationResultSource(enum.StrEnum):
    OPENDPD_STUDIO = "opendpd-studio"
    LEGACY_LOG_IMPORT = "legacy-log-import"
    MOCK = "mock"

    def visit(
        self,
        opendpd_studio: typing.Callable[[], T_Result],
        legacy_log_import: typing.Callable[[], T_Result],
        mock: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvaluationResultSource.OPENDPD_STUDIO:
            return opendpd_studio()
        if self is EvaluationResultSource.LEGACY_LOG_IMPORT:
            return legacy_log_import()
        if self is EvaluationResultSource.MOCK:
            return mock()
