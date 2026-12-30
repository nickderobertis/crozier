

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityProfileGender(enum.StrEnum):
    """
    Gender of the entity.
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
        if self is NlpSaftEntityProfileGender.MASCULINE:
            return masculine()
        if self is NlpSaftEntityProfileGender.FEMININE:
            return feminine()
        if self is NlpSaftEntityProfileGender.NEUTER:
            return neuter()
        if self is NlpSaftEntityProfileGender.PLURAL:
            return plural()
