

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1NormalizedVertex(UniversalBaseModel):
    """
    A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
    """

    x: typing.Optional[float] = pydantic.Field(default=None)
    """
    X coordinate.
    """

    y: typing.Optional[float] = pydantic.Field(default=None)
    """
    Y coordinate (starts from the top of the image).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
