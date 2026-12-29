

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .img2img_params_scheduler import Img2ImgParamsScheduler
from .inpaint_params_scheduler import InpaintParamsScheduler
from .txt2img_params_scheduler import Txt2ImgParamsScheduler


class GeneratedBlobParametersUsed_Txt2Img(UniversalBaseModel):
    params_type: typing.Literal["txt2img"] = "txt2img"
    guidance: typing.Optional[float] = None
    height: typing.Optional[int] = None
    model: typing.Optional[str] = None
    negative_prompt: typing.Optional[str] = None
    prompt: str
    safety_filter: typing.Optional[bool] = None
    scheduler: typing.Optional[Txt2ImgParamsScheduler] = None
    seed: typing.Optional[int] = None
    steps: typing.Optional[int] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeneratedBlobParametersUsed_Img2Img(UniversalBaseModel):
    params_type: typing.Literal["img2img"] = "img2img"
    guidance: typing.Optional[float] = None
    initial_image: str
    model: typing.Optional[str] = None
    negative_prompt: typing.Optional[str] = None
    prompt: str
    safety_filter: typing.Optional[bool] = None
    scheduler: typing.Optional[Img2ImgParamsScheduler] = None
    seed: typing.Optional[int] = None
    steps: typing.Optional[int] = None
    strength: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeneratedBlobParametersUsed_Inpaint(UniversalBaseModel):
    params_type: typing.Literal["inpaint"] = "inpaint"
    guidance: typing.Optional[float] = None
    initial_image: str
    mask: str
    model: typing.Optional[str] = None
    negative_prompt: typing.Optional[str] = None
    prompt: str
    safety_filter: typing.Optional[bool] = None
    scheduler: typing.Optional[InpaintParamsScheduler] = None
    seed: typing.Optional[int] = None
    steps: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GeneratedBlobParametersUsed = typing_extensions.Annotated[
    typing.Union[
        GeneratedBlobParametersUsed_Txt2Img, GeneratedBlobParametersUsed_Img2Img, GeneratedBlobParametersUsed_Inpaint
    ],
    pydantic.Field(discriminator="params_type"),
]
