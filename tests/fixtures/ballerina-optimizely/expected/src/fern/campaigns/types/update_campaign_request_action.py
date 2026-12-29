

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateCampaignRequestAction(enum.StrEnum):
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
        if self is UpdateCampaignRequestAction.PUBLISH:
            return publish()
        if self is UpdateCampaignRequestAction.START:
            return start()
        if self is UpdateCampaignRequestAction.PAUSE:
            return pause()
        if self is UpdateCampaignRequestAction.RESUME:
            return resume()
        if self is UpdateCampaignRequestAction.UNARCHIVE:
            return unarchive()
