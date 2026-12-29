

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .render_video_crop_aspect_ratio import RenderVideoCropAspectRatio


class RenderVideoCrop(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to perform cropping
    """

    aspect_ratio: typing.Optional[RenderVideoCropAspectRatio] = None
    smart_crop: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Auto-picks the main subject to focus on while cropping.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
