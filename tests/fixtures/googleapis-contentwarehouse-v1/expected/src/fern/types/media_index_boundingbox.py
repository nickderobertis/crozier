

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MediaIndexBoundingbox(UniversalBaseModel):
    """
    Stores coordinates corresponding to the dimensions of the box surrounding the region of interest. Coordinates may be normalized or absolute depending on the implementation and signal corresponding to this field.
    """

    area_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="areaFraction"),
        pydantic.Field(
            alias="areaFraction",
            description="The area of the region as a fraction of the image. The value is in the range (0, 1).",
        ),
    ] = None
    """
    The area of the region as a fraction of the image. The value is in the range (0, 1).
    """

    xmax: typing.Optional[float] = None
    xmin: typing.Optional[float] = None
    ymax: typing.Optional[float] = None
    ymin: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
