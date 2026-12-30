

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2EventsIdInteractRequestInteraction(enum.StrEnum):
    OK = "ok"
    YES = "yes"
    NO = "no"
    RESET = "reset"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        reset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutApiV2EventsIdInteractRequestInteraction.OK:
            return ok()
        if self is PutApiV2EventsIdInteractRequestInteraction.YES:
            return yes()
        if self is PutApiV2EventsIdInteractRequestInteraction.NO:
            return no()
        if self is PutApiV2EventsIdInteractRequestInteraction.RESET:
            return reset()
