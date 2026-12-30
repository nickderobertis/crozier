

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStage(enum.StrEnum):
    """
    Which stage of the run-start verb a request drives.

    The single ``POST /v1/runs`` verb supports ``prepare`` for readiness-gated,
    expiring capacity; ``commit`` for exact request and actor-role binding;
    ``release`` for an uncommitted reservation; and the pre-existing one-shot
    ``start`` compatibility path.
    """

    START = "start"
    PREPARE = "prepare"
    COMMIT = "commit"
    RELEASE = "release"

    def visit(
        self,
        start: typing.Callable[[], T_Result],
        prepare: typing.Callable[[], T_Result],
        commit: typing.Callable[[], T_Result],
        release: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunStage.START:
            return start()
        if self is RunStage.PREPARE:
            return prepare()
        if self is RunStage.COMMIT:
            return commit()
        if self is RunStage.RELEASE:
            return release()
