

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PackageManifestKind(enum.StrEnum):
    FULL = "full"
    SHARE = "share"

    def visit(self, full: typing.Callable[[], T_Result], share: typing.Callable[[], T_Result]) -> T_Result:
        if self is PackageManifestKind.FULL:
            return full()
        if self is PackageManifestKind.SHARE:
            return share()
