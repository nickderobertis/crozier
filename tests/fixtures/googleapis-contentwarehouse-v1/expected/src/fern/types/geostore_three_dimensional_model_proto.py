

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_with_height_proto import GeostorePointWithHeightProto


class GeostoreThreeDimensionalModelProto(UniversalBaseModel):
    point_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="pointIndices"),
        pydantic.Field(alias="pointIndices", description="Triangle vertex indices, each triple defines a triangle."),
    ] = None
    """
    Triangle vertex indices, each triple defines a triangle.
    """

    points: typing.Optional[typing.List[GeostorePointWithHeightProto]] = pydantic.Field(default=None)
    """
    We store a triangular mesh in indexed format. Points array.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
