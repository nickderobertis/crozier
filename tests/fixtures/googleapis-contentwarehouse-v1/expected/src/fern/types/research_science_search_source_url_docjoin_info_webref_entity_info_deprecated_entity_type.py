

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType(enum.StrEnum):
    """
    DEPRECATED. See entity_type instead.
    """

    UNKNOWN = "UNKNOWN"
    FIELD_OF_STUDY = "FIELD_OF_STUDY"
    GEO = "GEO"
    ORGANIZATION = "ORGANIZATION"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        field_of_study: typing.Callable[[], T_Result],
        geo: typing.Callable[[], T_Result],
        organization: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType.UNKNOWN:
            return unknown()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType.FIELD_OF_STUDY:
            return field_of_study()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType.GEO:
            return geo()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType.ORGANIZATION:
            return organization()
