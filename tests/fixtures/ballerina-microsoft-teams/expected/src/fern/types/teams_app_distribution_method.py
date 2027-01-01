

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeamsAppDistributionMethod(enum.StrEnum):
    STORE = "store"
    ORGANIZATION = "organization"
    SIDELOADED = "sideloaded"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        store: typing.Callable[[], T_Result],
        organization: typing.Callable[[], T_Result],
        sideloaded: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TeamsAppDistributionMethod.STORE:
            return store()
        if self is TeamsAppDistributionMethod.ORGANIZATION:
            return organization()
        if self is TeamsAppDistributionMethod.SIDELOADED:
            return sideloaded()
        if self is TeamsAppDistributionMethod.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
