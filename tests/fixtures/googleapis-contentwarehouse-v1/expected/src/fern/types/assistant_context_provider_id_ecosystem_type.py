

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderIdEcosystemType(enum.StrEnum):
    """
    Ecosystem type for this provider.
    """

    ECOSYSTEM_TYPE_UNSPECIFIED = "ECOSYSTEM_TYPE_UNSPECIFIED"
    NATIVE = "NATIVE"
    CAST = "CAST"

    def visit(
        self,
        ecosystem_type_unspecified: typing.Callable[[], T_Result],
        native: typing.Callable[[], T_Result],
        cast: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderIdEcosystemType.ECOSYSTEM_TYPE_UNSPECIFIED:
            return ecosystem_type_unspecified()
        if self is AssistantContextProviderIdEcosystemType.NATIVE:
            return native()
        if self is AssistantContextProviderIdEcosystemType.CAST:
            return cast()
