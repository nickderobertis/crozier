

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperUserReportUserReportedThumbnailUseCase(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    TRAIN = "TRAIN"
    EVAL = "EVAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        train: typing.Callable[[], T_Result],
        eval: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperUserReportUserReportedThumbnailUseCase.UNKNOWN:
            return unknown()
        if self is DrishtiVesperUserReportUserReportedThumbnailUseCase.TRAIN:
            return train()
        if self is DrishtiVesperUserReportUserReportedThumbnailUseCase.EVAL:
            return eval()
