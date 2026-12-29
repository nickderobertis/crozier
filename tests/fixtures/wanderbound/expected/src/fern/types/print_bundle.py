

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .album_with_media import AlbumWithMedia
from .segment import Segment
from .step_read import StepRead


class PrintBundle(UniversalBaseModel):
    """
    Everything needed for PDF rendering in one response.
    """

    album: AlbumWithMedia
    steps: typing.List[StepRead]
    segments: typing.List[Segment]
    total_distance_km: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
