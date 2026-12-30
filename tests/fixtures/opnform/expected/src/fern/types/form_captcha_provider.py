

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormCaptchaProvider(enum.StrEnum):
    RECAPTCHA = "recaptcha"
    HCAPTCHA = "hcaptcha"

    def visit(self, recaptcha: typing.Callable[[], T_Result], hcaptcha: typing.Callable[[], T_Result]) -> T_Result:
        if self is FormCaptchaProvider.RECAPTCHA:
            return recaptcha()
        if self is FormCaptchaProvider.HCAPTCHA:
            return hcaptcha()
