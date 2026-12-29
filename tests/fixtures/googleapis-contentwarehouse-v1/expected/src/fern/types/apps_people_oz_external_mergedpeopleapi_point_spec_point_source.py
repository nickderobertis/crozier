

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource(enum.StrEnum):
    UNKNOWN_POINT_SOURCE = "UNKNOWN_POINT_SOURCE"
    POINT_SOURCE_UNSPECIFIED = "POINT_SOURCE_UNSPECIFIED"
    USER_PROVIDED = "USER_PROVIDED"
    SYSTEM_PROVIDED = "SYSTEM_PROVIDED"
    USER_CONFIRMED = "USER_CONFIRMED"

    def visit(
        self,
        unknown_point_source: typing.Callable[[], T_Result],
        point_source_unspecified: typing.Callable[[], T_Result],
        user_provided: typing.Callable[[], T_Result],
        system_provided: typing.Callable[[], T_Result],
        user_confirmed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource.UNKNOWN_POINT_SOURCE:
            return unknown_point_source()
        if self is AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource.POINT_SOURCE_UNSPECIFIED:
            return point_source_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource.USER_PROVIDED:
            return user_provided()
        if self is AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource.SYSTEM_PROVIDED:
            return system_provided()
        if self is AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource.USER_CONFIRMED:
            return user_confirmed()
