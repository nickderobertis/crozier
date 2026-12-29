

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CleanupKind(enum.StrEnum):
    """
    The kind of thread-owned state one deletion cleanup item removes.

    Deliberately a kind and never a locator: it names *what class of state* a
    delete touched, so both the durable cleanup manifest and the delete
    response can speak it, while the concrete checkpoint id or artifact path
    stays inside the control plane.
    """

    CHECKPOINT = "checkpoint"
    ARTIFACT_FILE = "artifact_file"

    def visit(
        self, checkpoint: typing.Callable[[], T_Result], artifact_file: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CleanupKind.CHECKPOINT:
            return checkpoint()
        if self is CleanupKind.ARTIFACT_FILE:
            return artifact_file()
