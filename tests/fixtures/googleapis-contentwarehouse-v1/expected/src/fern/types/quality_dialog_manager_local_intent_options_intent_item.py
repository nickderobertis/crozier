

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDialogManagerLocalIntentOptionsIntentItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ADDRESS = "ADDRESS"
    CALL = "CALL"
    DIRECTIONS = "DIRECTIONS"
    HOURS = "HOURS"
    INTERNAL_FOOD_ORDERING = "INTERNAL_FOOD_ORDERING"
    NEXT = "NEXT"
    MENU = "MENU"
    PHONE_NUMBER = "PHONE_NUMBER"
    RESERVATIONS = "RESERVATIONS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
        call: typing.Callable[[], T_Result],
        directions: typing.Callable[[], T_Result],
        hours: typing.Callable[[], T_Result],
        internal_food_ordering: typing.Callable[[], T_Result],
        next: typing.Callable[[], T_Result],
        menu: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        reservations: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.UNKNOWN:
            return unknown()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.ADDRESS:
            return address()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.CALL:
            return call()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.DIRECTIONS:
            return directions()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.HOURS:
            return hours()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.INTERNAL_FOOD_ORDERING:
            return internal_food_ordering()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.NEXT:
            return next()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.MENU:
            return menu()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.PHONE_NUMBER:
            return phone_number()
        if self is QualityDialogManagerLocalIntentOptionsIntentItem.RESERVATIONS:
            return reservations()
