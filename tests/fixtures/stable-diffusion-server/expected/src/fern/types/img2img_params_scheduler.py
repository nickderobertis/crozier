

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Img2ImgParamsScheduler(enum.StrEnum):
    """
    The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.
    """

    PLMS = "plms"
    DDIM = "ddim"
    K_LMS = "k-lms"

    def visit(
        self,
        plms: typing.Callable[[], T_Result],
        ddim: typing.Callable[[], T_Result],
        k_lms: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Img2ImgParamsScheduler.PLMS:
            return plms()
        if self is Img2ImgParamsScheduler.DDIM:
            return ddim()
        if self is Img2ImgParamsScheduler.K_LMS:
            return k_lms()
