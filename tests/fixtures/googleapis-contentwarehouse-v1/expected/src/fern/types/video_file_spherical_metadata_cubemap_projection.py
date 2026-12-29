

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VideoFileSphericalMetadataCubemapProjection(UniversalBaseModel):
    """
    Specifies usage of cubemap projection.
    """

    layout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Values 0 to 255 are reserved for current and future layouts. Value of 0 corresponds to a grid with 3 columns and 2 rows as follows: | right face | left face | up face | | down face | front face | back face |
    """

    padding: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of pixels to pad from the edge of each cube face
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
