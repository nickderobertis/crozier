

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_api_xtag_list import ImageRepositoryApiXtagList
from .image_repository_frame_identifier_preview_frame_zero_variant_preview_length import (
    ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength,
)


class ImageRepositoryFrameIdentifierPreviewFrameZeroVariant(UniversalBaseModel):
    """
    This variant defines the frame to be the first frame of the video's generated preview.
    """

    preview_length: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFrameIdentifierPreviewFrameZeroVariantPreviewLength],
        FieldMetadata(alias="previewLength"),
        pydantic.Field(alias="previewLength"),
    ] = None
    xtag_list: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryApiXtagList],
        FieldMetadata(alias="xtagList"),
        pydantic.Field(
            alias="xtagList",
            description="All xtags used in the generation of the preview. The same frame generated from the same preview with different xtags will likely have different bytes (such as, for example, resulting from a different aspect ratio).",
        ),
    ] = None
    """
    All xtags used in the generation of the preview. The same frame generated from the same preview with different xtags will likely have different bytes (such as, for example, resulting from a different aspect ratio).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
