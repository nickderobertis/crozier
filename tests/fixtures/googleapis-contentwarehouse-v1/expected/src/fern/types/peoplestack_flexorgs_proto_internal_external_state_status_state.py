

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PeoplestackFlexorgsProtoInternalExternalStateStatusState(enum.StrEnum):
    INTERNAL_EXTERNAL_STATE_UNSPECIFIED = "INTERNAL_EXTERNAL_STATE_UNSPECIFIED"
    INTERNAL = "INTERNAL"
    EXTERNAL = "EXTERNAL"
    NOT_APPLICABLE = "NOT_APPLICABLE"

    def visit(
        self,
        internal_external_state_unspecified: typing.Callable[[], T_Result],
        internal: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusState.INTERNAL_EXTERNAL_STATE_UNSPECIFIED:
            return internal_external_state_unspecified()
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusState.INTERNAL:
            return internal()
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusState.EXTERNAL:
            return external()
        if self is PeoplestackFlexorgsProtoInternalExternalStateStatusState.NOT_APPLICABLE:
            return not_applicable()
