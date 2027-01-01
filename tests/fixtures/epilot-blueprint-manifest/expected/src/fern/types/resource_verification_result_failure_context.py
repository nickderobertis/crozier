

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceVerificationResultFailureContext(enum.StrEnum):
    """
    Explains whether this result is likely downstream of another failed resource.
    """

    DEPENDS_ON_FAILED_RESOURCE = "depends_on_failed_resource"
    MAY_BE_CAUSED_BY_FAILED_DEPENDENCY = "may_be_caused_by_failed_dependency"

    def visit(
        self,
        depends_on_failed_resource: typing.Callable[[], T_Result],
        may_be_caused_by_failed_dependency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceVerificationResultFailureContext.DEPENDS_ON_FAILED_RESOURCE:
            return depends_on_failed_resource()
        if self is ResourceVerificationResultFailureContext.MAY_BE_CAUSED_BY_FAILED_DEPENDENCY:
            return may_be_caused_by_failed_dependency()
