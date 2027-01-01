

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateSupportInquiryRequestType(enum.StrEnum):
    BUG = "bug"
    FEATURE_REQUEST = "feature-request"
    SUPPORT = "support"
    JOB_APPLICATION = "job-application"

    def visit(
        self,
        bug: typing.Callable[[], T_Result],
        feature_request: typing.Callable[[], T_Result],
        support: typing.Callable[[], T_Result],
        job_application: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateSupportInquiryRequestType.BUG:
            return bug()
        if self is CreateSupportInquiryRequestType.FEATURE_REQUEST:
            return feature_request()
        if self is CreateSupportInquiryRequestType.SUPPORT:
            return support()
        if self is CreateSupportInquiryRequestType.JOB_APPLICATION:
            return job_application()
