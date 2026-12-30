

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewAudioOverviewSpatialAudioMode(enum.StrEnum):
    SPATIAL_AUDIO_MODE_UNKNOWN = "SPATIAL_AUDIO_MODE_UNKNOWN"
    SPATIAL_AUDIO_MODE_NON_SPATIAL = "SPATIAL_AUDIO_MODE_NON_SPATIAL"
    SPATIAL_AUDIO_MODE_SPATIAL = "SPATIAL_AUDIO_MODE_SPATIAL"

    def visit(
        self,
        spatial_audio_mode_unknown: typing.Callable[[], T_Result],
        spatial_audio_mode_non_spatial: typing.Callable[[], T_Result],
        spatial_audio_mode_spatial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewAudioOverviewSpatialAudioMode.SPATIAL_AUDIO_MODE_UNKNOWN:
            return spatial_audio_mode_unknown()
        if self is VideoMediaOverviewAudioOverviewSpatialAudioMode.SPATIAL_AUDIO_MODE_NON_SPATIAL:
            return spatial_audio_mode_non_spatial()
        if self is VideoMediaOverviewAudioOverviewSpatialAudioMode.SPATIAL_AUDIO_MODE_SPATIAL:
            return spatial_audio_mode_spatial()
