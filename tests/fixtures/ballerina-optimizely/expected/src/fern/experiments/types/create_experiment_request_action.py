

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateExperimentRequestAction(enum.StrEnum):
    PUBLISH = "publish"
    START = "start"
    PAUSE = "pause"

    def visit(
        self,
        publish: typing.Callable[[], T_Result],
        start: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateExperimentRequestAction.PUBLISH:
            return publish()
        if self is CreateExperimentRequestAction.START:
            return start()
        if self is CreateExperimentRequestAction.PAUSE:
            return pause()
