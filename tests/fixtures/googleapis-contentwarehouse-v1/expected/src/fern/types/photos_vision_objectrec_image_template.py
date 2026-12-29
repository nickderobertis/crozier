

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_vision_objectrec_geo_location import PhotosVisionObjectrecGeoLocation
from .photos_vision_objectrec_global_feature import PhotosVisionObjectrecGlobalFeature
from .photos_vision_objectrec_image_template_sub_set import PhotosVisionObjectrecImageTemplateSubSet
from .photos_vision_objectrec_roi import PhotosVisionObjectrecRoi


class PhotosVisionObjectrecImageTemplate(UniversalBaseModel):
    """
    ImageTemplate contains local and/or global features generated from one image. User-defined members can be set to any value within the constraints outlined below. Algorithms usually pass these through without evaluation, unless documented otherwise. Next id: 29
    """

    author_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorName"),
        pydantic.Field(
            alias="authorName", description="Name of the author or image source. User-defined. Must be NULL-terminated."
        ),
    ] = None
    """
    Name of the author or image source. User-defined. Must be NULL-terminated.
    """

    corpus: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier for which corpus the image belongs to. Currently Cyclone uses this field in: - photos_vision_objectrec.SpatialMatcherRequest.residual_template to select which spatial matcher should be applied to the candidate matches - photos_vision_objectrec.CustomCorpusQuantizer to map a custom corpus to one or more posting lists
    """

    geo_location: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecGeoLocation],
        FieldMetadata(alias="geoLocation"),
        pydantic.Field(
            alias="geoLocation",
            description="The geolocation of the image. Assumed to represent the location where the photo was taken from.",
        ),
    ] = None
    """
    The geolocation of the image. Assumed to represent the location where the photo was taken from.
    """

    global_feature: typing_extensions.Annotated[
        typing.Optional[typing.List[PhotosVisionObjectrecGlobalFeature]],
        FieldMetadata(alias="globalFeature"),
        pydantic.Field(alias="globalFeature"),
    ] = None
    image_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="imageHeight"), pydantic.Field(alias="imageHeight")
    ] = None
    image_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageId"),
        pydantic.Field(alias="imageId", description="Unique identifier for the image used to compute this template."),
    ] = None
    """
    Unique identifier for the image used to compute this template.
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageUrl"),
        pydantic.Field(
            alias="imageUrl",
            description="URL or filename of the image used to compute this template. User-defined. Must contain only ASCII characters and be NULL-terminated.",
        ),
    ] = None
    """
    URL or filename of the image used to compute this template. User-defined. Must contain only ASCII characters and be NULL-terminated.
    """

    image_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageWidth"),
        pydantic.Field(alias="imageWidth", description="Dimension of the image used to compute this template."),
    ] = None
    """
    Dimension of the image used to compute this template.
    """

    info: typing.Optional[str] = None
    object_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="objectInfo"),
        pydantic.Field(
            alias="objectInfo", description="Tags pertaining to this image. User-defined. Must be NULL-terminated."
        ),
    ] = None
    """
    Tags pertaining to this image. User-defined. Must be NULL-terminated.
    """

    object_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectName"),
        pydantic.Field(
            alias="objectName",
            description="Name of the object/scene depicted. User-defined. Must contain only ASCII characters and be NULL-terminated.",
        ),
    ] = None
    """
    Name of the object/scene depicted. User-defined. Must contain only ASCII characters and be NULL-terminated.
    """

    opaque_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="opaqueData"),
        pydantic.Field(
            alias="opaqueData",
            description="Opaque template data. May be used to pass through additional data from template sources to processing modules, that is not already covered by other members of this PB. It is the responsibility of processing modules to verify that the data is in a compatible format.",
        ),
    ] = None
    """
    Opaque template data. May be used to pass through additional data from template sources to processing modules, that is not already covered by other members of this PB. It is the responsibility of processing modules to verify that the data is in a compatible format.
    """

    roi: typing.Optional[PhotosVisionObjectrecRoi] = pydantic.Field(default=None)
    """
    Region-of-interest: The bounding box of the object or scene depicted in the image.
    """

    subset: typing.Optional[typing.List[PhotosVisionObjectrecImageTemplateSubSet]] = None
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Feature version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
