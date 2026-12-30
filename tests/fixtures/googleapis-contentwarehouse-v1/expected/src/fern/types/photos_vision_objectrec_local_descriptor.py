

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_vision_objectrec_feature_vector import PhotosVisionObjectrecFeatureVector
from .photos_vision_objectrec_matrix2d import PhotosVisionObjectrecMatrix2D


class PhotosVisionObjectrecLocalDescriptor(UniversalBaseModel):
    """
    LocalDescriptor holds interest point data and an optional local descriptor vector.
    """

    affine_matrix: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecMatrix2D],
        FieldMetadata(alias="affineMatrix"),
        pydantic.Field(
            alias="affineMatrix",
            description="Optional affine matrix. Supersedes scale and orientation if present. r' = affine_matrix.r + (x,y) defines an affine transform from the normalized image patch (in which the interest point is centered at the origin with scale 1) to the image. If the affine matrix is set, the following approximations are recommended: scale = sqrt(0.5 * (xx*xx + xy*xy + yx*yx + yy*yy)); orientation = atan2(yx - xy, xx + yy); If not present, the affine matrix can be computed from scale and orientation as: xx = scale * cos(orientation); xy = scale * -sin(orientation); yx = scale * sin(orientation); yy = scale * cos(orientation);",
        ),
    ] = None
    """
    Optional affine matrix. Supersedes scale and orientation if present. r' = affine_matrix.r + (x,y) defines an affine transform from the normalized image patch (in which the interest point is centered at the origin with scale 1) to the image. If the affine matrix is set, the following approximations are recommended: scale = sqrt(0.5 * (xx*xx + xy*xy + yx*yx + yy*yy)); orientation = atan2(yx - xy, xx + yy); If not present, the affine matrix can be computed from scale and orientation as: xx = scale * cos(orientation); xy = scale * -sin(orientation); yx = scale * sin(orientation); yy = scale * cos(orientation);
    """

    data: typing.Optional[str] = None
    data_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dataFactor"),
        pydantic.Field(
            alias="dataFactor",
            description="data_factor and data represent the local descriptor vector in a compressed format, using only 8 bit per value. Each byte of the data string yields one component of the local descriptor by bit-casting it to an int8 and multiplying it by data_factor. Protocol buffers do not support int8 directly.",
        ),
    ] = None
    """
    data_factor and data represent the local descriptor vector in a compressed format, using only 8 bit per value. Each byte of the data string yields one component of the local descriptor by bit-casting it to an int8 and multiplying it by data_factor. Protocol buffers do not support int8 directly.
    """

    feature_vector: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecFeatureVector],
        FieldMetadata(alias="featureVector"),
        pydantic.Field(alias="featureVector", description="Unquantized feature vector (float)."),
    ] = None
    """
    Unquantized feature vector (float).
    """

    opaque_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="opaqueData"),
        pydantic.Field(
            alias="opaqueData",
            description="Opaque descriptor data. May be used to pass through descriptor data from descriptor sources to processing modules, that is not already covered by data/data_factor and/or cannot be expressed as a vector of numbers. It is the responsibility of processing modules to verify that the data is in a compatible format.",
        ),
    ] = None
    """
    Opaque descriptor data. May be used to pass through descriptor data from descriptor sources to processing modules, that is not already covered by data/data_factor and/or cannot be expressed as a vector of numbers. It is the responsibility of processing modules to verify that the data is in a compatible format.
    """

    orientation: typing.Optional[float] = pydantic.Field(default=None)
    """
    Orientation is optional, as some interest point detectors don't compute it. The range of orientation is [-pi,pi).
    """

    scale: typing.Optional[float] = pydantic.Field(default=None)
    """
    Each interest point must have a characteristic scale > 0.
    """

    strength: typing.Optional[float] = pydantic.Field(default=None)
    """
    The strength or weight, indicating the relative significance of this point.
    """

    x: typing.Optional[float] = pydantic.Field(default=None)
    """
    The position in the image with sub-pixel accuracy. The center of the upper left pixel has coordinates (0.0, 0.0). Thus the range for x and y is (-0.5, width - 0.5) x (-0.5, height - 0.5).
    """

    y: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
