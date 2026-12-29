

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EapAuthenticationPhase2Auth(enum.StrEnum):
    PAP = "PAP"
    CHAP = "CHAP"
    MSCHAP = "MSCHAP"
    MSCHAPV2 = "MSCHAPV2"
    MD5 = "MD5"
    GTC = "GTC"
    OTP = "OTP"

    def visit(
        self,
        pap: typing.Callable[[], T_Result],
        chap: typing.Callable[[], T_Result],
        mschap: typing.Callable[[], T_Result],
        mschapv2: typing.Callable[[], T_Result],
        md5: typing.Callable[[], T_Result],
        gtc: typing.Callable[[], T_Result],
        otp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EapAuthenticationPhase2Auth.PAP:
            return pap()
        if self is EapAuthenticationPhase2Auth.CHAP:
            return chap()
        if self is EapAuthenticationPhase2Auth.MSCHAP:
            return mschap()
        if self is EapAuthenticationPhase2Auth.MSCHAPV2:
            return mschapv2()
        if self is EapAuthenticationPhase2Auth.MD5:
            return md5()
        if self is EapAuthenticationPhase2Auth.GTC:
            return gtc()
        if self is EapAuthenticationPhase2Auth.OTP:
            return otp()
