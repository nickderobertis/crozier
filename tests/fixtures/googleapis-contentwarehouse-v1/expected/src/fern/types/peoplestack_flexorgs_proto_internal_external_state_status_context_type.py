

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PeoplestackFlexorgsProtoInternalExternalStateStatusContextType(enum.StrEnum):
    INTERNAL_EXTERNAL_CONTEXT_UNSPECIFIED = "INTERNAL_EXTERNAL_CONTEXT_UNSPECIFIED"
    AUTOCOMPLETE = "AUTOCOMPLETE"

    def visit(
        self,
        internal_external_context_unspecified: typing.Callable[[], T_Result],
        autocomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusContextType.INTERNAL_EXTERNAL_CONTEXT_UNSPECIFIED:
            return internal_external_context_unspecified()
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusContextType.AUTOCOMPLETE:
            return autocomplete()
