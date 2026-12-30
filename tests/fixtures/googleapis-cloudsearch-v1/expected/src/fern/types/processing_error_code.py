

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessingErrorCode(enum.StrEnum):
    """
    Error code indicating the nature of the error.
    """

    PROCESSING_ERROR_CODE_UNSPECIFIED = "PROCESSING_ERROR_CODE_UNSPECIFIED"
    MALFORMED_REQUEST = "MALFORMED_REQUEST"
    UNSUPPORTED_CONTENT_FORMAT = "UNSUPPORTED_CONTENT_FORMAT"
    INDIRECT_BROKEN_ACL = "INDIRECT_BROKEN_ACL"
    ACL_CYCLE = "ACL_CYCLE"

    def visit(
        self,
        processing_error_code_unspecified: typing.Callable[[], T_Result],
        malformed_request: typing.Callable[[], T_Result],
        unsupported_content_format: typing.Callable[[], T_Result],
        indirect_broken_acl: typing.Callable[[], T_Result],
        acl_cycle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessingErrorCode.PROCESSING_ERROR_CODE_UNSPECIFIED:
            return processing_error_code_unspecified()
        if self is ProcessingErrorCode.MALFORMED_REQUEST:
            return malformed_request()
        if self is ProcessingErrorCode.UNSUPPORTED_CONTENT_FORMAT:
            return unsupported_content_format()
        if self is ProcessingErrorCode.INDIRECT_BROKEN_ACL:
            return indirect_broken_acl()
        if self is ProcessingErrorCode.ACL_CYCLE:
            return acl_cycle()
