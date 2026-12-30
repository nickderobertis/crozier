

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .album_chapter import AlbumChapter
from .album_meta_hidden_headers_item import AlbumMetaHiddenHeadersItem
from .album_meta_media_resolution_warning_preset import AlbumMetaMediaResolutionWarningPreset
from .date_range import DateRange


class AlbumMeta(UniversalBaseModel):
    """
    GET/PATCH response - everything except media.
    """

    colors: typing.Dict[str, typing.Any]
    hidden_steps: typing.Optional[typing.List[int]] = None
    hidden_headers: typing.Optional[typing.List[AlbumMetaHiddenHeadersItem]] = None
    maps_ranges: typing.Optional[typing.List[DateRange]] = None
    chapters: typing.Optional[typing.List[AlbumChapter]] = None
    font: typing.Optional[str] = None
    body_font: typing.Optional[str] = None
    safe_margin_mm: typing.Optional[int] = None
    show_page_numbers: typing.Optional[bool] = None
    interior_bleed_mm: typing.Optional[float] = None
    cover_bleed_mm: typing.Optional[float] = None
    media_resolution_warning_preset: typing.Optional[AlbumMetaMediaResolutionWarningPreset] = None
    uid: int
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
