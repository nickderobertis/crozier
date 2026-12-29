

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonalizationMapsAliasAliasIdType(enum.StrEnum):
    UNKNOWN_ALIAS_TYPE = "UNKNOWN_ALIAS_TYPE"
    HOME = "HOME"
    WORK = "WORK"
    CONTACT = "CONTACT"
    NICKNAME = "NICKNAME"

    def visit(
        self,
        unknown_alias_type: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        work: typing.Callable[[], T_Result],
        contact: typing.Callable[[], T_Result],
        nickname: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PersonalizationMapsAliasAliasIdType.UNKNOWN_ALIAS_TYPE:
            return unknown_alias_type()
        if self is PersonalizationMapsAliasAliasIdType.HOME:
            return home()
        if self is PersonalizationMapsAliasAliasIdType.WORK:
            return work()
        if self is PersonalizationMapsAliasAliasIdType.CONTACT:
            return contact()
        if self is PersonalizationMapsAliasAliasIdType.NICKNAME:
            return nickname()
