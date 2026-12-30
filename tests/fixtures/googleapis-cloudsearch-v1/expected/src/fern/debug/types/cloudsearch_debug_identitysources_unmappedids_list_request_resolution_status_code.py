

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode(enum.StrEnum):
    CODE_UNSPECIFIED = "CODE_UNSPECIFIED"
    NOT_FOUND = "NOT_FOUND"
    IDENTITY_SOURCE_NOT_FOUND = "IDENTITY_SOURCE_NOT_FOUND"
    IDENTITY_SOURCE_MISCONFIGURED = "IDENTITY_SOURCE_MISCONFIGURED"
    TOO_MANY_MAPPINGS_FOUND = "TOO_MANY_MAPPINGS_FOUND"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    def visit(
        self,
        code_unspecified: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        identity_source_not_found: typing.Callable[[], T_Result],
        identity_source_misconfigured: typing.Callable[[], T_Result],
        too_many_mappings_found: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.CODE_UNSPECIFIED:
            return code_unspecified()
        if self is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.NOT_FOUND:
            return not_found()
        if self is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.IDENTITY_SOURCE_NOT_FOUND:
            return identity_source_not_found()
        if (
            self
            is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.IDENTITY_SOURCE_MISCONFIGURED
        ):
            return identity_source_misconfigured()
        if self is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.TOO_MANY_MAPPINGS_FOUND:
            return too_many_mappings_found()
        if self is CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode.INTERNAL_ERROR:
            return internal_error()
