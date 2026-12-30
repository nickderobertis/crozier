

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLinkKindFlagsGeoContainment(enum.StrEnum):
    NO_CONTAINMENT = "NO_CONTAINMENT"
    CONTAINED_BY = "CONTAINED_BY"
    CONTAINS = "CONTAINS"
    PARTIAL_OVERLAP = "PARTIAL_OVERLAP"
    HAS_STREET_NUMBER = "HAS_STREET_NUMBER"
    LOCATED_ON_STREET = "LOCATED_ON_STREET"

    def visit(
        self,
        no_containment: typing.Callable[[], T_Result],
        contained_by: typing.Callable[[], T_Result],
        contains: typing.Callable[[], T_Result],
        partial_overlap: typing.Callable[[], T_Result],
        has_street_number: typing.Callable[[], T_Result],
        located_on_street: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.NO_CONTAINMENT:
            return no_containment()
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.CONTAINED_BY:
            return contained_by()
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.CONTAINS:
            return contains()
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.PARTIAL_OVERLAP:
            return partial_overlap()
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.HAS_STREET_NUMBER:
            return has_street_number()
        if self is RepositoryWebrefLinkKindFlagsGeoContainment.LOCATED_ON_STREET:
            return located_on_street()
