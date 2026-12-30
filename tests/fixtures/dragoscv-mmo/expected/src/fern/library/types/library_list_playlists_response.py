

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .library_list_playlists_response_playlists_item import LibraryListPlaylistsResponsePlaylistsItem


class LibraryListPlaylistsResponse(UniversalBaseModel):
    playlists: typing.List[LibraryListPlaylistsResponsePlaylistsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
