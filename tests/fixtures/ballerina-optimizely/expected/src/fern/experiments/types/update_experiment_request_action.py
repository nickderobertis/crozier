

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateExperimentRequestAction(enum.StrEnum):
    PUBLISH = "publish"
    START = "start"
    PAUSE = "pause"
    RESUME = "resume"
    UNARCHIVE = "unarchive"

    def visit(
        self,
        publish: typing.Callable[[], T_Result],
        start: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
        unarchive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateExperimentRequestAction.PUBLISH:
            return publish()
        if self is UpdateExperimentRequestAction.START:
            return start()
        if self is UpdateExperimentRequestAction.PAUSE:
            return pause()
        if self is UpdateExperimentRequestAction.RESUME:
            return resume()
        if self is UpdateExperimentRequestAction.UNARCHIVE:
            return unarchive()
