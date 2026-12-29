

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataSourceReaderVersionMetadataReaderVersion(enum.StrEnum):
    ONE0 = "1.0"
    TWO0 = "2.0"
    TWO1 = "2.1"

    def visit(
        self,
        one0: typing.Callable[[], T_Result],
        two0: typing.Callable[[], T_Result],
        two1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataSourceReaderVersionMetadataReaderVersion.ONE0:
            return one0()
        if self is DataSourceReaderVersionMetadataReaderVersion.TWO0:
            return two0()
        if self is DataSourceReaderVersionMetadataReaderVersion.TWO1:
            return two1()
