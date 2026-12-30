

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .album_chapter import AlbumChapter
from .album_media import AlbumMedia
from .album_with_media_hidden_headers_item import AlbumWithMediaHiddenHeadersItem
from .album_with_media_media_resolution_warning_preset import AlbumWithMediaMediaResolutionWarningPreset
from .date_range import DateRange


class AlbumWithMedia(UniversalBaseModel):
    colors: typing.Dict[str, typing.Any]
    hidden_steps: typing.Optional[typing.List[int]] = None
    hidden_headers: typing.Optional[typing.List[AlbumWithMediaHiddenHeadersItem]] = None
    maps_ranges: typing.Optional[typing.List[DateRange]] = None
    chapters: typing.Optional[typing.List[AlbumChapter]] = None
    font: typing.Optional[str] = None
    body_font: typing.Optional[str] = None
    safe_margin_mm: typing.Optional[int] = None
    show_page_numbers: typing.Optional[bool] = None
    interior_bleed_mm: typing.Optional[float] = None
    cover_bleed_mm: typing.Optional[float] = None
    media_resolution_warning_preset: typing.Optional[AlbumWithMediaMediaResolutionWarningPreset] = None
    uid: int
    id: str
    media: typing.Optional[typing.List[AlbumMedia]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
