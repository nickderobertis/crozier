

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_vision_objectrec_local_descriptor import PhotosVisionObjectrecLocalDescriptor


class PhotosVisionObjectrecImageTemplateSubSet(UniversalBaseModel):
    """
    Each SubSet contains LocalDescriptors of a specific type. The type indicates which algorithm has been used to generate the descriptors. No enum is defined for the descriptor_type. For most applications it is sufficient to know if two descriptors are of the same or a different type, while ignoring the details of their generation. The descriptor type '0' is reserved and must not be used.
    """

    descriptor: typing.Optional[typing.List[PhotosVisionObjectrecLocalDescriptor]] = None
    descriptor_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="descriptorType"), pydantic.Field(alias="descriptorType")
    ] = None
    is_binary_descriptor: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBinaryDescriptor"),
        pydantic.Field(
            alias="isBinaryDescriptor",
            description="Used to indicate if the descriptor is binary or not. When decompressing feature this is useful to decide calling different decompression functions.",
        ),
    ] = None
    """
    Used to indicate if the descriptor is binary or not. When decompressing feature this is useful to decide calling different decompression functions.
    """

    num_descriptors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numDescriptors"),
        pydantic.Field(
            alias="numDescriptors",
            description="Used to store the number of descriptors for statistical purposes, if the descriptors themselves are not stored.",
        ),
    ] = None
    """
    Used to store the number of descriptors for statistical purposes, if the descriptors themselves are not stored.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
