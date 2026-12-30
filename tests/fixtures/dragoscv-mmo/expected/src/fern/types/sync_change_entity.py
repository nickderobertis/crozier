

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncChangeEntity(enum.StrEnum):
    TRACKS = "tracks"
    PLAYLISTS = "playlists"
    PLAYLIST_TRACKS = "playlist_tracks"
    TAGS = "tags"
    TRACK_TAGS = "track_tags"
    CUEPOINTS = "cuepoints"
    DAW_PROJECTS = "daw_projects"
    EDITOR_PROJECTS = "editor_projects"
    LIVE_SESSIONS = "live_sessions"
    MIXER_SETUPS = "mixer_setups"
    VISUALIZATION_PRESETS = "visualization_presets"
    PROJECT_SNAPSHOTS = "project_snapshots"
    PROJECT_ASSETS = "project_assets"
    DAW_TRACKS = "daw_tracks"
    DAW_CLIPS = "daw_clips"
    EDITOR_REGIONS = "editor_regions"
    LIVE_CUES = "live_cues"
    MIXER_CHANNELS = "mixer_channels"
    VIZ_LAYERS = "viz_layers"

    def visit(
        self,
        tracks: typing.Callable[[], T_Result],
        playlists: typing.Callable[[], T_Result],
        playlist_tracks: typing.Callable[[], T_Result],
        tags: typing.Callable[[], T_Result],
        track_tags: typing.Callable[[], T_Result],
        cuepoints: typing.Callable[[], T_Result],
        daw_projects: typing.Callable[[], T_Result],
        editor_projects: typing.Callable[[], T_Result],
        live_sessions: typing.Callable[[], T_Result],
        mixer_setups: typing.Callable[[], T_Result],
        visualization_presets: typing.Callable[[], T_Result],
        project_snapshots: typing.Callable[[], T_Result],
        project_assets: typing.Callable[[], T_Result],
        daw_tracks: typing.Callable[[], T_Result],
        daw_clips: typing.Callable[[], T_Result],
        editor_regions: typing.Callable[[], T_Result],
        live_cues: typing.Callable[[], T_Result],
        mixer_channels: typing.Callable[[], T_Result],
        viz_layers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncChangeEntity.TRACKS:
            return tracks()
        if self is SyncChangeEntity.PLAYLISTS:
            return playlists()
        if self is SyncChangeEntity.PLAYLIST_TRACKS:
            return playlist_tracks()
        if self is SyncChangeEntity.TAGS:
            return tags()
        if self is SyncChangeEntity.TRACK_TAGS:
            return track_tags()
        if self is SyncChangeEntity.CUEPOINTS:
            return cuepoints()
        if self is SyncChangeEntity.DAW_PROJECTS:
            return daw_projects()
        if self is SyncChangeEntity.EDITOR_PROJECTS:
            return editor_projects()
        if self is SyncChangeEntity.LIVE_SESSIONS:
            return live_sessions()
        if self is SyncChangeEntity.MIXER_SETUPS:
            return mixer_setups()
        if self is SyncChangeEntity.VISUALIZATION_PRESETS:
            return visualization_presets()
        if self is SyncChangeEntity.PROJECT_SNAPSHOTS:
            return project_snapshots()
        if self is SyncChangeEntity.PROJECT_ASSETS:
            return project_assets()
        if self is SyncChangeEntity.DAW_TRACKS:
            return daw_tracks()
        if self is SyncChangeEntity.DAW_CLIPS:
            return daw_clips()
        if self is SyncChangeEntity.EDITOR_REGIONS:
            return editor_regions()
        if self is SyncChangeEntity.LIVE_CUES:
            return live_cues()
        if self is SyncChangeEntity.MIXER_CHANNELS:
            return mixer_channels()
        if self is SyncChangeEntity.VIZ_LAYERS:
            return viz_layers()
