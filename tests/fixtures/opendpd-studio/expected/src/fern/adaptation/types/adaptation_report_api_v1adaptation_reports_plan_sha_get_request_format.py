

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat(enum.StrEnum):
    JSON = "json"
    MD = "md"

    def visit(self, json: typing.Callable[[], T_Result], md: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat.JSON:
            return json()
        if self is AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat.MD:
            return md()
