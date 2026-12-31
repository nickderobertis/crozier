

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PythonLockManifestV1SchemaVersion(enum.StrEnum):
    FROGLET_PYTHON_LOCK_V1 = "froglet.python-lock.v1"

    def visit(self, froglet_python_lock_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is PythonLockManifestV1SchemaVersion.FROGLET_PYTHON_LOCK_V1:
            return froglet_python_lock_v1()
