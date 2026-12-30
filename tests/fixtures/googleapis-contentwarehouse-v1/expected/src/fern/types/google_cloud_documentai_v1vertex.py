

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1Vertex(UniversalBaseModel):
    """
    A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
    """

    x: typing.Optional[int] = pydantic.Field(default=None)
    """
    X coordinate.
    """

    y: typing.Optional[int] = pydantic.Field(default=None)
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
