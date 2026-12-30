

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .img2img_params_scheduler import Img2ImgParamsScheduler


class Img2ImgParams(UniversalBaseModel):
    guidance: typing.Optional[float] = pydantic.Field(default=None)
    """
    Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).
    """

    initial_image: str = pydantic.Field()
    """
    The image to use as input for image generation. The image must have a width and height divisible by 8. 
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/'). 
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

    scheduler: typing.Optional[Img2ImgParamsScheduler] = pydantic.Field(default=None)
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

    strength: typing.Optional[float] = pydantic.Field(default=None)
    """
    Conceptually, indicates how much to transform the image. The image will be used as a starting point, adding more noise to it the larger the `strength`. The number of denoising steps depends on the amount of noise initially added. When `strength` is 1, it becomes pure noise, and the denoising process will run for the full number of iterations specified in `steps`. A value of 1, therefore, works like Txt2Img, essentially ignoring the reference image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
