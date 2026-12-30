

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_vision_objectrec_image_template import PhotosVisionObjectrecImageTemplate


class ImageUnderstandingIndexingFeature(UniversalBaseModel):
    """
    Image feature embedding proto. It supports various embedding formats: raw bytes, floating point values, and tokens.
    """

    bytes_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bytesValue"),
        pydantic.Field(
            alias="bytesValue",
            description="Multiple fields can be set. For example for Starburst V3, they can be used to store compressed byte, raw float feature, and tokens, respectively.",
        ),
    ] = None
    """
    Multiple fields can be set. For example for Starburst V3, they can be used to store compressed byte, raw float feature, and tokens, respectively.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="floatValue"), pydantic.Field(alias="floatValue")
    ] = None
    image_template: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecImageTemplate],
        FieldMetadata(alias="imageTemplate"),
        pydantic.Field(alias="imageTemplate", description="Local features."),
    ] = None
    """
    Local features.
    """

    int32value: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="int32Value"), pydantic.Field(alias="int32Value")
    ] = None
    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
