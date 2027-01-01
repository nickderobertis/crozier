

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintPatchStatus(enum.StrEnum):
    DRAFT = "draft"
    READY = "ready"
    APPLYING = "applying"
    APPLIED = "applied"
    PARTIAL = "partial"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        applying: typing.Callable[[], T_Result],
        applied: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintPatchStatus.DRAFT:
            return draft()
        if self is BlueprintPatchStatus.READY:
            return ready()
        if self is BlueprintPatchStatus.APPLYING:
            return applying()
        if self is BlueprintPatchStatus.APPLIED:
            return applied()
        if self is BlueprintPatchStatus.PARTIAL:
            return partial()
