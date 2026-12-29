

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetEndpointImg2ImgGetRequestParamsType(enum.StrEnum):
    IMG2IMG = "img2img"

    def visit(self, img2img: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEndpointImg2ImgGetRequestParamsType.IMG2IMG:
            return img2img()
