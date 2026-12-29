

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityGender(enum.StrEnum):
    """
    Gender for entity.
    """

    MASCULINE = "MASCULINE"
    FEMININE = "FEMININE"
    NEUTER = "NEUTER"
    PLURAL = "PLURAL"

    def visit(
        self,
        masculine: typing.Callable[[], T_Result],
        feminine: typing.Callable[[], T_Result],
        neuter: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityGender.MASCULINE:
            return masculine()
        if self is NlpSaftEntityGender.FEMININE:
            return feminine()
        if self is NlpSaftEntityGender.NEUTER:
            return neuter()
        if self is NlpSaftEntityGender.PLURAL:
            return plural()
