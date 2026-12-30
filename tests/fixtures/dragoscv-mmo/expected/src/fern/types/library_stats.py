

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .library_stats_bpm_ranges_item import LibraryStatsBpmRangesItem
from .library_stats_energy_stats_item import LibraryStatsEnergyStatsItem
from .library_stats_format_stats_item import LibraryStatsFormatStatsItem
from .library_stats_genre_stats_item import LibraryStatsGenreStatsItem
from .library_stats_health import LibraryStatsHealth
from .library_stats_key_stats_item import LibraryStatsKeyStatsItem
from .track import Track


class LibraryStats(UniversalBaseModel):
    total: int
    processed: int
    unprocessed: int
    analyzed: int
    favorites: int
    avg_bpm: typing_extensions.Annotated[int, FieldMetadata(alias="avgBpm"), pydantic.Field(alias="avgBpm")]
    total_duration: typing_extensions.Annotated[
        float, FieldMetadata(alias="totalDuration"), pydantic.Field(alias="totalDuration")
    ]
    total_size: typing_extensions.Annotated[float, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]
    playlist_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="playlistCount"), pydantic.Field(alias="playlistCount")
    ]
    genre_stats: typing_extensions.Annotated[
        typing.List[LibraryStatsGenreStatsItem], FieldMetadata(alias="genreStats"), pydantic.Field(alias="genreStats")
    ]
    energy_stats: typing_extensions.Annotated[
        typing.List[LibraryStatsEnergyStatsItem],
        FieldMetadata(alias="energyStats"),
        pydantic.Field(alias="energyStats"),
    ]
    bpm_ranges: typing_extensions.Annotated[
        typing.List[LibraryStatsBpmRangesItem], FieldMetadata(alias="bpmRanges"), pydantic.Field(alias="bpmRanges")
    ]
    key_stats: typing_extensions.Annotated[
        typing.List[LibraryStatsKeyStatsItem], FieldMetadata(alias="keyStats"), pydantic.Field(alias="keyStats")
    ]
    format_stats: typing_extensions.Annotated[
        typing.List[LibraryStatsFormatStatsItem],
        FieldMetadata(alias="formatStats"),
        pydantic.Field(alias="formatStats"),
    ]
    health: LibraryStatsHealth
    recent_tracks: typing_extensions.Annotated[
        typing.List[Track], FieldMetadata(alias="recentTracks"), pydantic.Field(alias="recentTracks")
    ]
    top_rated: typing_extensions.Annotated[
        typing.List[Track], FieldMetadata(alias="topRated"), pydantic.Field(alias="topRated")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
