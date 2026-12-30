

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityProfileNature(enum.StrEnum):
    """
    Nature of the entity.
    """

    UNKNOWN = "UNKNOWN"
    CONCEPT = "CONCEPT"
    THING = "THING"
    ESTABLISHMENT = "ESTABLISHMENT"
    INDIVIDUAL = "INDIVIDUAL"
    GIVEN_NAME = "GIVEN_NAME"
    FAMILY_NAME = "FAMILY_NAME"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        concept: typing.Callable[[], T_Result],
        thing: typing.Callable[[], T_Result],
        establishment: typing.Callable[[], T_Result],
        individual: typing.Callable[[], T_Result],
        given_name: typing.Callable[[], T_Result],
        family_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityProfileNature.UNKNOWN:
            return unknown()
        if self is NlpSaftEntityProfileNature.CONCEPT:
            return concept()
        if self is NlpSaftEntityProfileNature.THING:
            return thing()
        if self is NlpSaftEntityProfileNature.ESTABLISHMENT:
            return establishment()
        if self is NlpSaftEntityProfileNature.INDIVIDUAL:
            return individual()
        if self is NlpSaftEntityProfileNature.GIVEN_NAME:
            return given_name()
        if self is NlpSaftEntityProfileNature.FAMILY_NAME:
            return family_name()
