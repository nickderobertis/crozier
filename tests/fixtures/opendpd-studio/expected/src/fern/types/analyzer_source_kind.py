

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzerSourceKind(enum.StrEnum):
    GENERATED = "generated"
    UPLOAD = "upload"
    DATASET = "dataset"
    VIRTUAL_PA = "virtual_pa"

    def visit(
        self,
        generated: typing.Callable[[], T_Result],
        upload: typing.Callable[[], T_Result],
        dataset: typing.Callable[[], T_Result],
        virtual_pa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzerSourceKind.GENERATED:
            return generated()
        if self is AnalyzerSourceKind.UPLOAD:
            return upload()
        if self is AnalyzerSourceKind.DATASET:
            return dataset()
        if self is AnalyzerSourceKind.VIRTUAL_PA:
            return virtual_pa()
