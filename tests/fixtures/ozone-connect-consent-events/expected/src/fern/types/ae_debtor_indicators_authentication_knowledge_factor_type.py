

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationKnowledgeFactorType(enum.StrEnum):
    PIN = "PIN"
    PASSWORD = "Password"
    SECURITY_QUESTION = "SecurityQuestion"
    SMSOTP = "SMSOTP"
    EMAIL_OTP = "EmailOTP"
    OTP_PUSH = "OTPPush"
    OTHER = "Other"

    def visit(
        self,
        pin: typing.Callable[[], T_Result],
        password: typing.Callable[[], T_Result],
        security_question: typing.Callable[[], T_Result],
        smsotp: typing.Callable[[], T_Result],
        email_otp: typing.Callable[[], T_Result],
        otp_push: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.PIN:
            return pin()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.PASSWORD:
            return password()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.SECURITY_QUESTION:
            return security_question()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.SMSOTP:
            return smsotp()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.EMAIL_OTP:
            return email_otp()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.OTP_PUSH:
            return otp_push()
        if self is AeDebtorIndicatorsAuthenticationKnowledgeFactorType.OTHER:
            return other()
