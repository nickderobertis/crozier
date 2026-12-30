

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreGConceptInstanceProtoProminence(enum.StrEnum):
    """
    The relative prominence of this category to this feature according to the data provider, as one of the values from the enum above. Prominence is a measure of how well the given GConcept describes the feature. An example is a gas station with convenience store and ATM. All three GConcepts are very relevant, but the gas_station GConcept is the most prominent. If the prominence of this GConcept is unknown, this field should not be set.
    """

    NON_PRIMARY = "NON_PRIMARY"
    PRIMARY = "PRIMARY"

    def visit(self, non_primary: typing.Callable[[], T_Result], primary: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeostoreGConceptInstanceProtoProminence.NON_PRIMARY:
            return non_primary()
        if self is GeostoreGConceptInstanceProtoProminence.PRIMARY:
            return primary()
