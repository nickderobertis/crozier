

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .image_data import ImageData
from .image_repository_frame_identifier import ImageRepositoryFrameIdentifier


class ImageRepositoryFramePerdoc(UniversalBaseModel):
    """
    Only one of timestamp_msec or frame_identifier should be set. timestamp_msec is the old identifier for frames, and is still used on thumbnail frames. frame_identifier should be used on other kinds of frames (e.g. preview frame zero).
    """

    frame_identifier: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFrameIdentifier],
        FieldMetadata(alias="frameIdentifier"),
        pydantic.Field(alias="frameIdentifier"),
    ] = None
    perdoc: typing.Optional[ImageData] = None
    timestamp_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timestampMsec"),
        pydantic.Field(
            alias="timestampMsec",
            description="Timestamp (in msec) of the frame from the original video DEPRECATED: Use the timestamp_ms field in frame_identifier instead.",
        ),
    ] = None
    """
    Timestamp (in msec) of the frame from the original video DEPRECATED: Use the timestamp_ms field in frame_identifier instead.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ImageRepositoryFramePerdoc)
