

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsParsedResumeEducationItemLevel(enum.StrEnum):
    DIPLOMA = "diploma"
    ASSOCIATE = "associate"
    BACHELOR = "bachelor"
    MASTER = "master"
    DOCTORATE = "doctorate"

    def visit(
        self,
        diploma: typing.Callable[[], T_Result],
        associate: typing.Callable[[], T_Result],
        bachelor: typing.Callable[[], T_Result],
        master: typing.Callable[[], T_Result],
        doctorate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AtsParsedResumeEducationItemLevel.DIPLOMA:
            return diploma()
        if self is AtsParsedResumeEducationItemLevel.ASSOCIATE:
            return associate()
        if self is AtsParsedResumeEducationItemLevel.BACHELOR:
            return bachelor()
        if self is AtsParsedResumeEducationItemLevel.MASTER:
            return master()
        if self is AtsParsedResumeEducationItemLevel.DOCTORATE:
            return doctorate()
