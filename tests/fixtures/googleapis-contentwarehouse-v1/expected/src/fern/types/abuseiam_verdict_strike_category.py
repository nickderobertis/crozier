

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamVerdictStrikeCategory(enum.StrEnum):
    """
    Category of the strike if this is a strike verdict.
    """

    ES = "ES"
    CP = "CP"
    COPYRIGHT = "COPYRIGHT"
    BLOGGER = "BLOGGER"
    GRANDCENTRAL = "GRANDCENTRAL"
    DRIVE = "DRIVE"
    CLOUD = "CLOUD"
    SITES = "SITES"

    def visit(
        self,
        es: typing.Callable[[], T_Result],
        cp: typing.Callable[[], T_Result],
        copyright: typing.Callable[[], T_Result],
        blogger: typing.Callable[[], T_Result],
        grandcentral: typing.Callable[[], T_Result],
        drive: typing.Callable[[], T_Result],
        cloud: typing.Callable[[], T_Result],
        sites: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamVerdictStrikeCategory.ES:
            return es()
        if self is AbuseiamVerdictStrikeCategory.CP:
            return cp()
        if self is AbuseiamVerdictStrikeCategory.COPYRIGHT:
            return copyright()
        if self is AbuseiamVerdictStrikeCategory.BLOGGER:
            return blogger()
        if self is AbuseiamVerdictStrikeCategory.GRANDCENTRAL:
            return grandcentral()
        if self is AbuseiamVerdictStrikeCategory.DRIVE:
            return drive()
        if self is AbuseiamVerdictStrikeCategory.CLOUD:
            return cloud()
        if self is AbuseiamVerdictStrikeCategory.SITES:
            return sites()
