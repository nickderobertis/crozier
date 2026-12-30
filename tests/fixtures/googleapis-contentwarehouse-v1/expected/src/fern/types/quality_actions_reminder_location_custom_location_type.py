

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsReminderLocationCustomLocationType(enum.StrEnum):
    """
    Optional additional information about the types of the custom location. This field is not stored in backend, and is only used to plumb NLP information to fulfillment UI.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    BUSINESS = "BUSINESS"
    PLACE = "PLACE"
    ADDRESS = "ADDRESS"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        business: typing.Callable[[], T_Result],
        place: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsReminderLocationCustomLocationType.UNKNOWN_TYPE:
            return unknown_type()
        if self is QualityActionsReminderLocationCustomLocationType.BUSINESS:
            return business()
        if self is QualityActionsReminderLocationCustomLocationType.PLACE:
            return place()
        if self is QualityActionsReminderLocationCustomLocationType.ADDRESS:
            return address()
