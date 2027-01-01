

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TypeOptionGroup(enum.StrEnum):
    """
    Stable code for the Mina-sidor form section the type is shown under; null for income
    """

    HOUSING = "HOUSING"
    WORK_AND_STUDIES = "WORK_AND_STUDIES"
    HEALTH = "HEALTH"
    OTHER = "OTHER"

    def visit(
        self,
        housing: typing.Callable[[], T_Result],
        work_and_studies: typing.Callable[[], T_Result],
        health: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TypeOptionGroup.HOUSING:
            return housing()
        if self is TypeOptionGroup.WORK_AND_STUDIES:
            return work_and_studies()
        if self is TypeOptionGroup.HEALTH:
            return health()
        if self is TypeOptionGroup.OTHER:
            return other()
