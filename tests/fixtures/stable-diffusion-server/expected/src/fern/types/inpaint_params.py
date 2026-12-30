

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .inpaint_params_scheduler import InpaintParamsScheduler


class InpaintParams(UniversalBaseModel):
    guidance: typing.Optional[float] = pydantic.Field(default=None)
    """
    Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).
    """

    initial_image: str = pydantic.Field()
    """
    The image to use as input for image generation. It must have a width and height divisible by 8. 
    """

    mask: str = pydantic.Field()
    """
    The mask to use for image generation. It must have the same width and height as the initial image. It will be converted to a black-and-white image, wherein white indicates the area to be inpainted.
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model to use for image generation, e.g. 'runwayml/stable-diffusion-inpainting'.
    """

    negative_prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).
    """

    prompt: str = pydantic.Field()
    """
    The prompt to guide image generation.
    """

    safety_filter: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254
    """

    scheduler: typing.Optional[InpaintParamsScheduler] = pydantic.Field(default=None)
    """
    The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.
    """

    seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    The randomness seed to use for image generation. If not set, a random seed is used.
    """

    steps: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
