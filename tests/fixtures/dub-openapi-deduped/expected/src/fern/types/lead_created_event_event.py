

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeadCreatedEventEvent(enum.StrEnum):
    LEAD_CREATED = "lead.created"

    def visit(self, lead_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeadCreatedEventEvent.LEAD_CREATED:
            return lead_created()
