

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocRotatedBoundingBox(UniversalBaseModel):
    """
    Similar to goodoc.BoundingBox, but containing an angle of rotation, thus able to represent non-axis-aligned boxes. RotatedBoundingBox can be used in combination with BoundingBox to better represent non-axis-aligned page structural elements. In such case, two bounding boxes can be used per element. A RotatedBoundingBox that is rotated to tightly encompass the element; embedded (as tightly as possible) inside an axis-aligned BoundingBox. Note that there is some amount of ambiguity regarding what angle and vertex to use. Consider a square with axis-aligned diagonals: B / \\ A C \\ / D This can either be represented as a -45 degree rotation around A, a 45 degree rotation around B, a 135 degree rotation around C, or a -135 degree rotation around D. Which one you use depends on your use case, but one recommendation is to use the vertex that would be top left if the reader was reading it in the 'natural' orientation.
    """

    angle: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Angle"),
        pydantic.Field(
            alias="Angle",
            description="Angle of rotation of the original non-rotated box around the top left corner of the original non-rotated box, in clockwise degrees from the horizontal.",
        ),
    ] = None
    """
    Angle of rotation of the original non-rotated box around the top left corner of the original non-rotated box, in clockwise degrees from the horizontal.
    """

    height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Height"), pydantic.Field(alias="Height")
    ] = None
    left: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Left"),
        pydantic.Field(
            alias="Left",
            description="Coordinates and sizes are expressed in pixels, where the top-left pixel is (0, 0). The coordinates refer to the corner of the top-left vertex of the unrotated version of the box.",
        ),
    ] = None
    """
    Coordinates and sizes are expressed in pixels, where the top-left pixel is (0, 0). The coordinates refer to the corner of the top-left vertex of the unrotated version of the box.
    """

    top: typing_extensions.Annotated[typing.Optional[int], FieldMetadata(alias="Top"), pydantic.Field(alias="Top")] = (
        None
    )
    width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Width"), pydantic.Field(alias="Width")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
