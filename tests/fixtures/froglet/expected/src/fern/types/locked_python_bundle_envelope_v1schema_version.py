

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LockedPythonBundleEnvelopeV1SchemaVersion(enum.StrEnum):
    FROGLET_PYTHON_BUNDLE_V1 = "froglet.python-bundle.v1"

    def visit(self, froglet_python_bundle_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is LockedPythonBundleEnvelopeV1SchemaVersion.FROGLET_PYTHON_BUNDLE_V1:
            return froglet_python_bundle_v1()
