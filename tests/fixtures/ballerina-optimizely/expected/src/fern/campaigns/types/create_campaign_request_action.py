

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCampaignRequestAction(enum.StrEnum):
    PUBLISH = "publish"
    START = "start"

    def visit(self, publish: typing.Callable[[], T_Result], start: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCampaignRequestAction.PUBLISH:
            return publish()
        if self is CreateCampaignRequestAction.START:
            return start()
