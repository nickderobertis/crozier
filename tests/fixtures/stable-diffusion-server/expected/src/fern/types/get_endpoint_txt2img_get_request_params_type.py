

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetEndpointTxt2ImgGetRequestParamsType(enum.StrEnum):
    TXT2IMG = "txt2img"

    def visit(self, txt2img: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEndpointTxt2ImgGetRequestParamsType.TXT2IMG:
            return txt2img()
