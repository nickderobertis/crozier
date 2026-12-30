

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetSourceKind(enum.StrEnum):
    BUILTIN = "builtin"
    CSV_IMPORT = "csv_import"
    NUMPY_IMPORT = "numpy_import"
    LEGACY_DIR_IMPORT = "legacy_dir_import"

    def visit(
        self,
        builtin: typing.Callable[[], T_Result],
        csv_import: typing.Callable[[], T_Result],
        numpy_import: typing.Callable[[], T_Result],
        legacy_dir_import: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetSourceKind.BUILTIN:
            return builtin()
        if self is DatasetSourceKind.CSV_IMPORT:
            return csv_import()
        if self is DatasetSourceKind.NUMPY_IMPORT:
            return numpy_import()
        if self is DatasetSourceKind.LEGACY_DIR_IMPORT:
            return legacy_dir_import()
