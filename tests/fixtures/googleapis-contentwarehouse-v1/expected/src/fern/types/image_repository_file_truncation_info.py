

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_file_truncation_info_truncation_state import ImageRepositoryFileTruncationInfoTruncationState


class ImageRepositoryFileTruncationInfo(UniversalBaseModel):
    """
    Describes our knowledge about whether a stored file is truncated with respect to its original file online.
    """

    original_file_size_lower_bound_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalFileSizeLowerBoundBytes"),
        pydantic.Field(
            alias="originalFileSizeLowerBoundBytes", description="A lower bound on the original file's size."
        ),
    ] = None
    """
    A lower bound on the original file's size.
    """

    truncation_state: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFileTruncationInfoTruncationState],
        FieldMetadata(alias="truncationState"),
        pydantic.Field(
            alias="truncationState",
            description="Indicates whether the stored file is equal to the original file (COMPLETE), is only a prefix (TRUNCATED), or that we don't know (UNKNOWN, the default).",
        ),
    ] = None
    """
    Indicates whether the stored file is equal to the original file (COMPLETE), is only a prefix (TRUNCATED), or that we don't know (UNKNOWN, the default).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
