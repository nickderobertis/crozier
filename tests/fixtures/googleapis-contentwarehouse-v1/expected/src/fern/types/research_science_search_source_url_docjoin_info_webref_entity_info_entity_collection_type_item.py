

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem(enum.StrEnum):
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
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem.UNKNOWN:
            return unknown()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem.FIELD_OF_STUDY:
            return field_of_study()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem.GEO:
            return geo()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem.ORGANIZATION:
            return organization()
