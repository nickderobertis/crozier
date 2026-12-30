

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .image_repository_frame_perdoc import ImageRepositoryFramePerdoc


class ImageRepositoryFramePerdocs(UniversalBaseModel):
    """
    This proto stores perdocs extracted from video frames.
    """

    frame_perdoc: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryFramePerdoc]],
        FieldMetadata(alias="framePerdoc"),
        pydantic.Field(alias="framePerdoc"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ImageRepositoryFramePerdocs)
