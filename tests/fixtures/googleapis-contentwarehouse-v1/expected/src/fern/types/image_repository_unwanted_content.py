

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_unwanted_content_deletion_reason import ImageRepositoryUnwantedContentDeletionReason
from .image_repository_unwanted_content_hide_reason import ImageRepositoryUnwantedContentHideReason


class ImageRepositoryUnwantedContent(UniversalBaseModel):
    """
    To indicate whether the image or video is to be deleted from the repository due to legal reasons or hidden from search results.
    """

    deletion_reason: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryUnwantedContentDeletionReason],
        FieldMetadata(alias="deletionReason"),
        pydantic.Field(alias="deletionReason"),
    ] = None
    hide_reason: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryUnwantedContentHideReason],
        FieldMetadata(alias="hideReason"),
        pydantic.Field(alias="hideReason"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
