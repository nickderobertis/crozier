

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImageRepositoryShoppingProductInformationBoundingBox(UniversalBaseModel):
    """
    Contains the coordinates of the normalized bounding box.
    """

    h: typing.Optional[float] = pydantic.Field(default=None)
    """
    The vertical height of the bounding box (ymax - ymin + 1), normalized by image height with range [0,1].
    """

    w: typing.Optional[float] = pydantic.Field(default=None)
    """
    The horizontal width of the bound box (xmax - xmin + 1), normalized by image width with range [0,1].
    """

    x: typing.Optional[float] = pydantic.Field(default=None)
    """
    The x coordinate (xmin), normalized by image width with range [0,1).
    """

    y: typing.Optional[float] = pydantic.Field(default=None)
    """
    The y coordinate (ymin), normalized by image height with range [0,1).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
