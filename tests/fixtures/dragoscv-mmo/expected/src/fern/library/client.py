

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.analyze_options import AnalyzeOptions
from ..types.analyzer_health_report import AnalyzerHealthReport
from ..types.analyzer_status import AnalyzerStatus
from ..types.category_or_all import CategoryOrAll
from ..types.library_stats import LibraryStats
from ..types.success import Success
from ..types.track import Track
from .raw_client import AsyncRawLibraryClient, RawLibraryClient
from .types.library_add_playlist_tracks_response import LibraryAddPlaylistTracksResponse
from .types.library_analyze_batches_response import LibraryAnalyzeBatchesResponse
from .types.library_analyze_cancel_batch_response import LibraryAnalyzeCancelBatchResponse
from .types.library_analyze_cancel_job_response import LibraryAnalyzeCancelJobResponse
from .types.library_analyze_clear_completed_request_filter import LibraryAnalyzeClearCompletedRequestFilter
from .types.library_analyze_clear_completed_response import LibraryAnalyzeClearCompletedResponse
from .types.library_analyze_clear_queue_response import LibraryAnalyzeClearQueueResponse
from .types.library_analyze_get_job_response import LibraryAnalyzeGetJobResponse
from .types.library_analyze_gpu_install_request_target import LibraryAnalyzeGpuInstallRequestTarget
from .types.library_analyze_gpu_install_response import LibraryAnalyzeGpuInstallResponse
from .types.library_analyze_logs_response import LibraryAnalyzeLogsResponse
from .types.library_analyze_pause_response import LibraryAnalyzePauseResponse
from .types.library_analyze_remove_completed_response import LibraryAnalyzeRemoveCompletedResponse
from .types.library_analyze_restart_response import LibraryAnalyzeRestartResponse
from .types.library_analyze_resume_response import LibraryAnalyzeResumeResponse
from .types.library_analyze_resync_response import LibraryAnalyzeResyncResponse
from .types.library_analyze_retry_all_failed_response import LibraryAnalyzeRetryAllFailedResponse
from .types.library_analyze_retry_failed_response import LibraryAnalyzeRetryFailedResponse
from .types.library_analyze_retry_job_response import LibraryAnalyzeRetryJobResponse
from .types.library_analyze_tracks_response import LibraryAnalyzeTracksResponse
from .types.library_clean_rekordbox_drive_response import LibraryCleanRekordboxDriveResponse
from .types.library_create_download_response import LibraryCreateDownloadResponse
from .types.library_create_playlist_response import LibraryCreatePlaylistResponse
from .types.library_get_track_response import LibraryGetTrackResponse
from .types.library_hide_tracks_response import LibraryHideTracksResponse
from .types.library_ingest_tracks_response import LibraryIngestTracksResponse
from .types.library_list_downloads_response import LibraryListDownloadsResponse
from .types.library_list_drives_response import LibraryListDrivesResponse
from .types.library_list_genres_response import LibraryListGenresResponse
from .types.library_list_keys_response import LibraryListKeysResponse
from .types.library_list_playlist_tracks_response import LibraryListPlaylistTracksResponse
from .types.library_list_playlists_response import LibraryListPlaylistsResponse
from .types.library_list_saved_drives_response import LibraryListSavedDrivesResponse
from .types.library_list_scan_logs_response import LibraryListScanLogsResponse
from .types.library_list_tags_response import LibraryListTagsResponse
from .types.library_list_tracks_request_order import LibraryListTracksRequestOrder
from .types.library_list_tracks_request_sort import LibraryListTracksRequestSort
from .types.library_list_tracks_response import LibraryListTracksResponse
from .types.library_rekordbox_export_request_auto_crates_item import LibraryRekordboxExportRequestAutoCratesItem
from .types.library_rekordbox_export_request_transcode import LibraryRekordboxExportRequestTranscode
from .types.library_reorder_playlist_response import LibraryReorderPlaylistResponse
from .types.library_save_drive_response import LibrarySaveDriveResponse
from .types.library_toggle_track_favorite_response import LibraryToggleTrackFavoriteResponse
from .types.library_usb_copy_response import LibraryUsbCopyResponse


OMIT = typing.cast(typing.Any, ...)


class LibraryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLibraryClient
        """
        return self._raw_client

    def list_tracks(
        self,
        *,
        genre: typing.Optional[str] = None,
        subgenre: typing.Optional[str] = None,
        min_bpm: typing.Optional[int] = None,
        max_bpm: typing.Optional[int] = None,
        energy: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        is_processed: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        is_hidden: typing.Optional[bool] = None,
        tag: typing.Optional[str] = None,
        rating: typing.Optional[int] = None,
        album: typing.Optional[str] = None,
        artist: typing.Optional[str] = None,
        year: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        mood: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[LibraryListTracksRequestSort] = None,
        order: typing.Optional[LibraryListTracksRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryListTracksResponse:
        """
        Parameters
        ----------
        genre : typing.Optional[str]
            Comma-separated list.

        subgenre : typing.Optional[str]

        min_bpm : typing.Optional[int]

        max_bpm : typing.Optional[int]

        energy : typing.Optional[int]

        search : typing.Optional[str]

        key : typing.Optional[str]
            Comma-separated Camelot or musical keys.

        is_processed : typing.Optional[bool]

        is_favorite : typing.Optional[bool]

        is_hidden : typing.Optional[bool]

        tag : typing.Optional[str]
            Comma-separated list.

        rating : typing.Optional[int]

        album : typing.Optional[str]

        artist : typing.Optional[str]

        year : typing.Optional[int]

        label : typing.Optional[str]

        mood : typing.Optional[str]

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        sort : typing.Optional[LibraryListTracksRequestSort]

        order : typing.Optional[LibraryListTracksRequestOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListTracksResponse
            Page of tracks

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_tracks()
        """
        _response = self._raw_client.list_tracks(
            genre=genre,
            subgenre=subgenre,
            min_bpm=min_bpm,
            max_bpm=max_bpm,
            energy=energy,
            search=search,
            key=key,
            is_processed=is_processed,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            tag=tag,
            rating=rating,
            album=album,
            artist=artist,
            year=year,
            label=label,
            mood=mood,
            page=page,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def get_track(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryGetTrackResponse:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryGetTrackResponse
            Track

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.get_track(
            id=1,
        )
        """
        _response = self._raw_client.get_track(id, request_options=request_options)
        return _response.data

    def delete_track(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.delete_track(
            id=1,
        )
        """
        _response = self._raw_client.delete_track(id, request_options=request_options)
        return _response.data

    def update_track(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        filepath: typing.Optional[str] = OMIT,
        filename: typing.Optional[str] = OMIT,
        artist: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        album: typing.Optional[str] = OMIT,
        remix: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        bpm: typing.Optional[float] = OMIT,
        key_camelot: typing.Optional[str] = OMIT,
        key_musical: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        energy: typing.Optional[int] = OMIT,
        genre: typing.Optional[str] = OMIT,
        subgenre: typing.Optional[str] = OMIT,
        mood: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        vocal_type: typing.Optional[str] = OMIT,
        set_position: typing.Optional[str] = OMIT,
        mixability: typing.Optional[int] = OMIT,
        is_processed: typing.Optional[bool] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        format: typing.Optional[str] = OMIT,
        bitrate: typing.Optional[int] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        added_at: typing.Optional[str] = OMIT,
        analyzed_at: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        tags: typing.Optional[str] = OMIT,
        artwork_url: typing.Optional[str] = OMIT,
        musicbrainz_id: typing.Optional[str] = OMIT,
        release_mbid: typing.Optional[str] = OMIT,
        isrc: typing.Optional[str] = OMIT,
        year: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        lyrics: typing.Optional[str] = OMIT,
        synced_lyrics: typing.Optional[str] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        source_url: typing.Optional[str] = OMIT,
        source_platform: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        related_track_id: typing.Optional[int] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        is_offline_available: typing.Optional[bool] = OMIT,
        stems_status: typing.Optional[str] = OMIT,
        stems_vocals_path: typing.Optional[str] = OMIT,
        stems_drums_path: typing.Optional[str] = OMIT,
        stems_bass_path: typing.Optional[str] = OMIT,
        stems_melody_path: typing.Optional[str] = OMIT,
        stems_analyzed_at: typing.Optional[str] = OMIT,
        stems_model: typing.Optional[str] = OMIT,
        stems_error: typing.Optional[str] = OMIT,
        loudness_lufs: typing.Optional[float] = OMIT,
        loudness_true_peak_dbfs: typing.Optional[float] = OMIT,
        loudness_range_lu: typing.Optional[float] = OMIT,
        acoustid_fingerprint: typing.Optional[str] = OMIT,
        acoustid_id: typing.Optional[str] = OMIT,
        bpm_confidence: typing.Optional[float] = OMIT,
        key_confidence: typing.Optional[float] = OMIT,
        beats: typing.Optional[str] = OMIT,
        downbeats: typing.Optional[str] = OMIT,
        chord_progression: typing.Optional[str] = OMIT,
        structure_segments: typing.Optional[str] = OMIT,
        dsp_analyzed_at: typing.Optional[str] = OMIT,
        sha256: typing.Optional[str] = OMIT,
        field_versions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        `id`, `userId` and `filepath` are stripped from the body.

        Parameters
        ----------
        id_ : int
            Numeric track id; non-numeric values answer 404.

        id : typing.Optional[int]

        user_id : typing.Optional[str]

        filepath : typing.Optional[str]

        filename : typing.Optional[str]

        artist : typing.Optional[str]

        title : typing.Optional[str]

        album : typing.Optional[str]

        remix : typing.Optional[str]

        label : typing.Optional[str]

        bpm : typing.Optional[float]

        key_camelot : typing.Optional[str]

        key_musical : typing.Optional[str]

        duration : typing.Optional[int]

        energy : typing.Optional[int]

        genre : typing.Optional[str]

        subgenre : typing.Optional[str]

        mood : typing.Optional[str]

        color : typing.Optional[str]

        vocal_type : typing.Optional[str]

        set_position : typing.Optional[str]

        mixability : typing.Optional[int]

        is_processed : typing.Optional[bool]

        file_size : typing.Optional[int]

        format : typing.Optional[str]

        bitrate : typing.Optional[int]

        sample_rate : typing.Optional[int]

        added_at : typing.Optional[str]

        analyzed_at : typing.Optional[str]

        rating : typing.Optional[int]

        is_favorite : typing.Optional[bool]

        tags : typing.Optional[str]
            JSON-encoded string array.

        artwork_url : typing.Optional[str]

        musicbrainz_id : typing.Optional[str]

        release_mbid : typing.Optional[str]

        isrc : typing.Optional[str]

        year : typing.Optional[int]

        comment : typing.Optional[str]

        lyrics : typing.Optional[str]

        synced_lyrics : typing.Optional[str]

        is_hidden : typing.Optional[bool]

        source_url : typing.Optional[str]

        source_platform : typing.Optional[str]

        source_id : typing.Optional[str]

        related_track_id : typing.Optional[int]

        device_id : typing.Optional[str]

        is_offline_available : typing.Optional[bool]

        stems_status : typing.Optional[str]

        stems_vocals_path : typing.Optional[str]

        stems_drums_path : typing.Optional[str]

        stems_bass_path : typing.Optional[str]

        stems_melody_path : typing.Optional[str]

        stems_analyzed_at : typing.Optional[str]

        stems_model : typing.Optional[str]

        stems_error : typing.Optional[str]

        loudness_lufs : typing.Optional[float]

        loudness_true_peak_dbfs : typing.Optional[float]

        loudness_range_lu : typing.Optional[float]

        acoustid_fingerprint : typing.Optional[str]

        acoustid_id : typing.Optional[str]

        bpm_confidence : typing.Optional[float]

        key_confidence : typing.Optional[float]

        beats : typing.Optional[str]
            JSON-encoded number array.

        downbeats : typing.Optional[str]
            JSON-encoded number array.

        chord_progression : typing.Optional[str]
            JSON-encoded array.

        structure_segments : typing.Optional[str]
            JSON-encoded array.

        dsp_analyzed_at : typing.Optional[str]

        sha256 : typing.Optional[str]

        field_versions : typing.Optional[str]
            JSON-encoded map of column to ISO-8601 timestamp.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.update_track(
            id_=1,
        )
        """
        _response = self._raw_client.update_track(
            id_,
            id=id,
            user_id=user_id,
            filepath=filepath,
            filename=filename,
            artist=artist,
            title=title,
            album=album,
            remix=remix,
            label=label,
            bpm=bpm,
            key_camelot=key_camelot,
            key_musical=key_musical,
            duration=duration,
            energy=energy,
            genre=genre,
            subgenre=subgenre,
            mood=mood,
            color=color,
            vocal_type=vocal_type,
            set_position=set_position,
            mixability=mixability,
            is_processed=is_processed,
            file_size=file_size,
            format=format,
            bitrate=bitrate,
            sample_rate=sample_rate,
            added_at=added_at,
            analyzed_at=analyzed_at,
            rating=rating,
            is_favorite=is_favorite,
            tags=tags,
            artwork_url=artwork_url,
            musicbrainz_id=musicbrainz_id,
            release_mbid=release_mbid,
            isrc=isrc,
            year=year,
            comment=comment,
            lyrics=lyrics,
            synced_lyrics=synced_lyrics,
            is_hidden=is_hidden,
            source_url=source_url,
            source_platform=source_platform,
            source_id=source_id,
            related_track_id=related_track_id,
            device_id=device_id,
            is_offline_available=is_offline_available,
            stems_status=stems_status,
            stems_vocals_path=stems_vocals_path,
            stems_drums_path=stems_drums_path,
            stems_bass_path=stems_bass_path,
            stems_melody_path=stems_melody_path,
            stems_analyzed_at=stems_analyzed_at,
            stems_model=stems_model,
            stems_error=stems_error,
            loudness_lufs=loudness_lufs,
            loudness_true_peak_dbfs=loudness_true_peak_dbfs,
            loudness_range_lu=loudness_range_lu,
            acoustid_fingerprint=acoustid_fingerprint,
            acoustid_id=acoustid_id,
            bpm_confidence=bpm_confidence,
            key_confidence=key_confidence,
            beats=beats,
            downbeats=downbeats,
            chord_progression=chord_progression,
            structure_segments=structure_segments,
            dsp_analyzed_at=dsp_analyzed_at,
            sha256=sha256,
            field_versions=field_versions,
            request_options=request_options,
        )
        return _response.data

    def toggle_track_favorite(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryToggleTrackFavoriteResponse:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryToggleTrackFavoriteResponse
            New favourite state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.toggle_track_favorite(
            id=1,
        )
        """
        _response = self._raw_client.toggle_track_favorite(id, request_options=request_options)
        return _response.data

    def set_track_rating(
        self, id: int, *, rating: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        rating : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.set_track_rating(
            id=1,
        )
        """
        _response = self._raw_client.set_track_rating(id, rating=rating, request_options=request_options)
        return _response.data

    def set_track_tags(
        self, id: int, *, tags: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        tags : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.set_track_tags(
            id=1,
            tags=["tags"],
        )
        """
        _response = self._raw_client.set_track_tags(id, tags=tags, request_options=request_options)
        return _response.data

    def hide_tracks(
        self,
        *,
        ids: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryHideTracksResponse:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[int]]

        hidden : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryHideTracksResponse
            Number of affected rows

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.hide_tracks()
        """
        _response = self._raw_client.hide_tracks(ids=ids, hidden=hidden, request_options=request_options)
        return _response.data

    def ingest_tracks(
        self,
        *,
        tracks: typing.Optional[typing.Sequence[Track]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryIngestTracksResponse:
        """
        Idempotent on `(user_id, filepath)`. Rows without `filepath` or `filename` are skipped. Body limit 64 MB.

        Parameters
        ----------
        tracks : typing.Optional[typing.Sequence[Track]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryIngestTracksResponse
            Ingest summary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.ingest_tracks()
        """
        _response = self._raw_client.ingest_tracks(tracks=tracks, request_options=request_options)
        return _response.data

    def list_genres(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListGenresResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListGenresResponse
            Genres

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_genres()
        """
        _response = self._raw_client.list_genres(request_options=request_options)
        return _response.data

    def list_keys(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListKeysResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListKeysResponse
            Keys

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_keys()
        """
        _response = self._raw_client.list_keys(request_options=request_options)
        return _response.data

    def list_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListTagsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListTagsResponse
            Tags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_tags()
        """
        _response = self._raw_client.list_tags(request_options=request_options)
        return _response.data

    def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryStats:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryStats
            Statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.get_stats()
        """
        _response = self._raw_client.get_stats(request_options=request_options)
        return _response.data

    def list_drives(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListDrivesResponse
            Drives

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_drives()
        """
        _response = self._raw_client.list_drives(request_options=request_options)
        return _response.data

    def watch_drives(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[str]:
        """
        Events: `drives` (AnnotatedDrive[]), `ping` (`{}`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        response = client.library.watch_drives()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.watch_drives(request_options=request_options) as r:
            yield from r.data

    def clean_rekordbox_drive(
        self,
        *,
        drive: str,
        include_one_library: typing.Optional[bool] = OMIT,
        include_contents: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCleanRekordboxDriveResponse:
        """
        Parameters
        ----------
        drive : str
            Absolute path.

        include_one_library : typing.Optional[bool]

        include_contents : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCleanRekordboxDriveResponse
            Clean result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.clean_rekordbox_drive(
            drive="drive",
        )
        """
        _response = self._raw_client.clean_rekordbox_drive(
            drive=drive,
            include_one_library=include_one_library,
            include_contents=include_contents,
            request_options=request_options,
        )
        return _response.data

    def usb_copy(
        self,
        *,
        track_ids: typing.Sequence[int],
        destination: str,
        music_subdir: typing.Optional[str] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryUsbCopyResponse:
        """
        Streams progress as SSE unless `stream` is false.

        Parameters
        ----------
        track_ids : typing.Sequence[int]

        destination : str
            Absolute path.

        music_subdir : typing.Optional[str]

        stream : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryUsbCopyResponse
            SSE progress (events `start`, `progress`, `done`) or a JSON summary when `stream` is false

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.usb_copy(
            track_ids=[1],
            destination="destination",
        )
        """
        _response = self._raw_client.usb_copy(
            track_ids=track_ids,
            destination=destination,
            music_subdir=music_subdir,
            stream=stream,
            request_options=request_options,
        )
        return _response.data

    def rekordbox_export(
        self,
        *,
        destination: str,
        track_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        playlist_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        auto_crates: typing.Optional[typing.Sequence[LibraryRekordboxExportRequestAutoCratesItem]] = OMIT,
        transcode: typing.Optional[LibraryRekordboxExportRequestTranscode] = OMIT,
        write_anlz: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[str]:
        """
        SSE. Events: `start` (`{tracks, playlists, destination}`), one event per exporter stage, `error` (`{error}`), `done` (`{}`).

        Parameters
        ----------
        destination : str
            Absolute path.

        track_ids : typing.Optional[typing.Sequence[int]]

        playlist_ids : typing.Optional[typing.Sequence[int]]

        auto_crates : typing.Optional[typing.Sequence[LibraryRekordboxExportRequestAutoCratesItem]]

        transcode : typing.Optional[LibraryRekordboxExportRequestTranscode]

        write_anlz : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        response = client.library.rekordbox_export(
            destination="destination",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.rekordbox_export(
            destination=destination,
            track_ids=track_ids,
            playlist_ids=playlist_ids,
            auto_crates=auto_crates,
            transcode=transcode,
            write_anlz=write_anlz,
            request_options=request_options,
        ) as r:
            yield from r.data

    def list_saved_drives(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListSavedDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListSavedDrivesResponse
            Saved drives

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_saved_drives()
        """
        _response = self._raw_client.list_saved_drives(request_options=request_options)
        return _response.data

    def save_drive(
        self,
        *,
        path: str,
        label: str,
        type: typing.Optional[str] = OMIT,
        format: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibrarySaveDriveResponse:
        """
        Parameters
        ----------
        path : str

        label : str

        type : typing.Optional[str]

        format : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibrarySaveDriveResponse
            Saved drive

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.save_drive(
            path="path",
            label="label",
        )
        """
        _response = self._raw_client.save_drive(
            path=path, label=label, type=type, format=format, request_options=request_options
        )
        return _response.data

    def delete_saved_drive(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.delete_saved_drive(
            id=1,
        )
        """
        _response = self._raw_client.delete_saved_drive(id, request_options=request_options)
        return _response.data

    def list_scan_logs(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListScanLogsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListScanLogsResponse
            Logs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_scan_logs()
        """
        _response = self._raw_client.list_scan_logs(limit=limit, request_options=request_options)
        return _response.data

    def list_playlists(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListPlaylistsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListPlaylistsResponse
            Playlists

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_playlists()
        """
        _response = self._raw_client.list_playlists(request_options=request_options)
        return _response.data

    def create_playlist(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCreatePlaylistResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCreatePlaylistResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.create_playlist(
            name="name",
        )
        """
        _response = self._raw_client.create_playlist(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_playlist(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.delete_playlist(
            id=1,
        )
        """
        _response = self._raw_client.delete_playlist(id, request_options=request_options)
        return _response.data

    def update_playlist(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.update_playlist(
            id=1,
        )
        """
        _response = self._raw_client.update_playlist(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def list_playlist_tracks(
        self,
        id: int,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryListPlaylistTracksResponse:
        """
        Parameters
        ----------
        id : int

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListPlaylistTracksResponse
            Page of tracks

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_playlist_tracks(
            id=1,
        )
        """
        _response = self._raw_client.list_playlist_tracks(
            id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def add_playlist_tracks(
        self,
        id: int,
        *,
        track_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAddPlaylistTracksResponse:
        """
        Deduplicated; only tracks owned by the user are added.

        Parameters
        ----------
        id : int

        track_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAddPlaylistTracksResponse
            Number added

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.add_playlist_tracks(
            id=1,
        )
        """
        _response = self._raw_client.add_playlist_tracks(id, track_ids=track_ids, request_options=request_options)
        return _response.data

    def remove_playlist_track(
        self, id: int, track_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int

        track_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.remove_playlist_track(
            id=1,
            track_id=1,
        )
        """
        _response = self._raw_client.remove_playlist_track(id, track_id, request_options=request_options)
        return _response.data

    def reorder_playlist(
        self, id: int, *, track_ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryReorderPlaylistResponse:
        """
        Parameters
        ----------
        id : int

        track_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryReorderPlaylistResponse
            Reordered

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.reorder_playlist(
            id=1,
            track_ids=[1],
        )
        """
        _response = self._raw_client.reorder_playlist(id, track_ids=track_ids, request_options=request_options)
        return _response.data

    def list_downloads(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListDownloadsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListDownloadsResponse
            Downloads

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.list_downloads()
        """
        _response = self._raw_client.list_downloads(limit=limit, request_options=request_options)
        return _response.data

    def create_download(
        self,
        *,
        url: str,
        id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        artist: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        thumbnail: typing.Optional[str] = OMIT,
        extractor: typing.Optional[str] = OMIT,
        file_path: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        format: typing.Optional[str] = OMIT,
        quality: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        track_id: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        downloaded_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCreateDownloadResponse:
        """
        Parameters
        ----------
        url : str

        id : typing.Optional[int]

        user_id : typing.Optional[str]

        title : typing.Optional[str]

        artist : typing.Optional[str]

        duration : typing.Optional[int]

        thumbnail : typing.Optional[str]

        extractor : typing.Optional[str]

        file_path : typing.Optional[str]

        file_size : typing.Optional[int]

        format : typing.Optional[str]

        quality : typing.Optional[str]

        status : typing.Optional[str]

        track_id : typing.Optional[int]

        error : typing.Optional[str]

        downloaded_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCreateDownloadResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.create_download(
            url="url",
        )
        """
        _response = self._raw_client.create_download(
            url=url,
            id=id,
            user_id=user_id,
            title=title,
            artist=artist,
            duration=duration,
            thumbnail=thumbnail,
            extractor=extractor,
            file_path=file_path,
            file_size=file_size,
            format=format,
            quality=quality,
            status=status,
            track_id=track_id,
            error=error,
            downloaded_at=downloaded_at,
            request_options=request_options,
        )
        return _response.data

    def analyze_tracks(
        self,
        *,
        track_ids: typing.Sequence[int],
        options: typing.Optional[AnalyzeOptions] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        batch_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeTracksResponse:
        """
        Parameters
        ----------
        track_ids : typing.Sequence[int]

        options : typing.Optional[AnalyzeOptions]

        batch_id : typing.Optional[str]

        batch_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeTracksResponse
            Enqueued jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_tracks(
            track_ids=[1],
        )
        """
        _response = self._raw_client.analyze_tracks(
            track_ids=track_ids,
            options=options,
            batch_id=batch_id,
            batch_label=batch_label,
            request_options=request_options,
        )
        return _response.data

    def analyze_status(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AnalyzerStatus:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Epoch milliseconds; adds `finishedSince`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerStatus
            Snapshot

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_status()
        """
        _response = self._raw_client.analyze_status(since=since, request_options=request_options)
        return _response.data

    def analyze_batches(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeBatchesResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeBatchesResponse
            Batches

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_batches()
        """
        _response = self._raw_client.analyze_batches(limit=limit, request_options=request_options)
        return _response.data

    def analyze_resync(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeResyncResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeResyncResponse
            Queue counts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_resync()
        """
        _response = self._raw_client.analyze_resync(request_options=request_options)
        return _response.data

    def analyze_get_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeGetJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeGetJobResponse
            Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_get_job(
            id="id",
        )
        """
        _response = self._raw_client.analyze_get_job(id, request_options=request_options)
        return _response.data

    def analyze_cancel_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeCancelJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeCancelJobResponse
            Whether a job was cancelled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_cancel_job(
            id="id",
        )
        """
        _response = self._raw_client.analyze_cancel_job(id, request_options=request_options)
        return _response.data

    def analyze_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeCancelBatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeCancelBatchResponse
            Number cancelled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_cancel_batch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.analyze_cancel_batch(batch_id, request_options=request_options)
        return _response.data

    def analyze_retry_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryJobResponse
            New job reference

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_retry_job(
            id="id",
        )
        """
        _response = self._raw_client.analyze_retry_job(id, request_options=request_options)
        return _response.data

    def analyze_clear_queue(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeClearQueueResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeClearQueueResponse
            Removed count

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_clear_queue()
        """
        _response = self._raw_client.analyze_clear_queue(category=category, request_options=request_options)
        return _response.data

    def analyze_pause(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzePauseResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzePauseResponse
            Paused

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_pause()
        """
        _response = self._raw_client.analyze_pause(category=category, request_options=request_options)
        return _response.data

    def analyze_resume(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeResumeResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeResumeResponse
            Resumed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_resume()
        """
        _response = self._raw_client.analyze_resume(category=category, request_options=request_options)
        return _response.data

    def analyze_remove_completed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRemoveCompletedResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRemoveCompletedResponse
            Whether an entry was removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_remove_completed(
            id="id",
        )
        """
        _response = self._raw_client.analyze_remove_completed(id, request_options=request_options)
        return _response.data

    def analyze_clear_completed(
        self,
        *,
        filter: typing.Optional[LibraryAnalyzeClearCompletedRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeClearCompletedResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[LibraryAnalyzeClearCompletedRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeClearCompletedResponse
            Removed count

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_clear_completed()
        """
        _response = self._raw_client.analyze_clear_completed(filter=filter, request_options=request_options)
        return _response.data

    def analyze_retry_failed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryFailedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryFailedResponse
            Enqueued jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_retry_failed()
        """
        _response = self._raw_client.analyze_retry_failed(request_options=request_options)
        return _response.data

    def analyze_retry_all_failed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryAllFailedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryAllFailedResponse
            Counts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_retry_all_failed()
        """
        _response = self._raw_client.analyze_retry_all_failed(request_options=request_options)
        return _response.data

    def analyze_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> AnalyzerHealthReport:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerHealthReport
            Health report

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_health()
        """
        _response = self._raw_client.analyze_health(request_options=request_options)
        return _response.data

    def analyze_gpu_install(
        self,
        *,
        target: typing.Optional[LibraryAnalyzeGpuInstallRequestTarget] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeGpuInstallResponse:
        """
        Parameters
        ----------
        target : typing.Optional[LibraryAnalyzeGpuInstallRequestTarget]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeGpuInstallResponse
            Install result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_gpu_install()
        """
        _response = self._raw_client.analyze_gpu_install(target=target, request_options=request_options)
        return _response.data

    def analyze_restart(
        self, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRestartResponse:
        """
        Parameters
        ----------
        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRestartResponse
            Restarted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_restart()
        """
        _response = self._raw_client.analyze_restart(force=force, request_options=request_options)
        return _response.data

    def analyze_logs(
        self,
        *,
        since: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeLogsResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeLogsResponse
            Log entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.analyze_logs()
        """
        _response = self._raw_client.analyze_logs(since=since, limit=limit, request_options=request_options)
        return _response.data

    def get_track_audio(
        self, id: int, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Whole file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.get_track_audio(
            id=1,
        )
        """
        with self._raw_client.get_track_audio(id, range=range, request_options=request_options) as r:
            yield from r.data

    def get_stem(
        self,
        track_id: int,
        stem: str,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        track_id : int

        stem : str
            File name such as `vocals.wav`, `drums.wav`, `bass.wav`, `other.wav`.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Whole file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.get_stem(
            track_id=1,
            stem="stem",
        )
        """
        with self._raw_client.get_stem(track_id, stem, range=range, request_options=request_options) as r:
            yield from r.data

    def get_track_peaks(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Binary Int16 little-endian, interleaved `[min, max]` pairs.

        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Peaks sidecar

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.library.get_track_peaks(
            id=1,
        )
        """
        with self._raw_client.get_track_peaks(id, request_options=request_options) as r:
            yield from r.data


class AsyncLibraryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLibraryClient
        """
        return self._raw_client

    async def list_tracks(
        self,
        *,
        genre: typing.Optional[str] = None,
        subgenre: typing.Optional[str] = None,
        min_bpm: typing.Optional[int] = None,
        max_bpm: typing.Optional[int] = None,
        energy: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        is_processed: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        is_hidden: typing.Optional[bool] = None,
        tag: typing.Optional[str] = None,
        rating: typing.Optional[int] = None,
        album: typing.Optional[str] = None,
        artist: typing.Optional[str] = None,
        year: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        mood: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[LibraryListTracksRequestSort] = None,
        order: typing.Optional[LibraryListTracksRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryListTracksResponse:
        """
        Parameters
        ----------
        genre : typing.Optional[str]
            Comma-separated list.

        subgenre : typing.Optional[str]

        min_bpm : typing.Optional[int]

        max_bpm : typing.Optional[int]

        energy : typing.Optional[int]

        search : typing.Optional[str]

        key : typing.Optional[str]
            Comma-separated Camelot or musical keys.

        is_processed : typing.Optional[bool]

        is_favorite : typing.Optional[bool]

        is_hidden : typing.Optional[bool]

        tag : typing.Optional[str]
            Comma-separated list.

        rating : typing.Optional[int]

        album : typing.Optional[str]

        artist : typing.Optional[str]

        year : typing.Optional[int]

        label : typing.Optional[str]

        mood : typing.Optional[str]

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        sort : typing.Optional[LibraryListTracksRequestSort]

        order : typing.Optional[LibraryListTracksRequestOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListTracksResponse
            Page of tracks

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_tracks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tracks(
            genre=genre,
            subgenre=subgenre,
            min_bpm=min_bpm,
            max_bpm=max_bpm,
            energy=energy,
            search=search,
            key=key,
            is_processed=is_processed,
            is_favorite=is_favorite,
            is_hidden=is_hidden,
            tag=tag,
            rating=rating,
            album=album,
            artist=artist,
            year=year,
            label=label,
            mood=mood,
            page=page,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def get_track(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryGetTrackResponse:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryGetTrackResponse
            Track

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.get_track(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_track(id, request_options=request_options)
        return _response.data

    async def delete_track(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.delete_track(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_track(id, request_options=request_options)
        return _response.data

    async def update_track(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        filepath: typing.Optional[str] = OMIT,
        filename: typing.Optional[str] = OMIT,
        artist: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        album: typing.Optional[str] = OMIT,
        remix: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        bpm: typing.Optional[float] = OMIT,
        key_camelot: typing.Optional[str] = OMIT,
        key_musical: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        energy: typing.Optional[int] = OMIT,
        genre: typing.Optional[str] = OMIT,
        subgenre: typing.Optional[str] = OMIT,
        mood: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        vocal_type: typing.Optional[str] = OMIT,
        set_position: typing.Optional[str] = OMIT,
        mixability: typing.Optional[int] = OMIT,
        is_processed: typing.Optional[bool] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        format: typing.Optional[str] = OMIT,
        bitrate: typing.Optional[int] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        added_at: typing.Optional[str] = OMIT,
        analyzed_at: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        tags: typing.Optional[str] = OMIT,
        artwork_url: typing.Optional[str] = OMIT,
        musicbrainz_id: typing.Optional[str] = OMIT,
        release_mbid: typing.Optional[str] = OMIT,
        isrc: typing.Optional[str] = OMIT,
        year: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        lyrics: typing.Optional[str] = OMIT,
        synced_lyrics: typing.Optional[str] = OMIT,
        is_hidden: typing.Optional[bool] = OMIT,
        source_url: typing.Optional[str] = OMIT,
        source_platform: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        related_track_id: typing.Optional[int] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        is_offline_available: typing.Optional[bool] = OMIT,
        stems_status: typing.Optional[str] = OMIT,
        stems_vocals_path: typing.Optional[str] = OMIT,
        stems_drums_path: typing.Optional[str] = OMIT,
        stems_bass_path: typing.Optional[str] = OMIT,
        stems_melody_path: typing.Optional[str] = OMIT,
        stems_analyzed_at: typing.Optional[str] = OMIT,
        stems_model: typing.Optional[str] = OMIT,
        stems_error: typing.Optional[str] = OMIT,
        loudness_lufs: typing.Optional[float] = OMIT,
        loudness_true_peak_dbfs: typing.Optional[float] = OMIT,
        loudness_range_lu: typing.Optional[float] = OMIT,
        acoustid_fingerprint: typing.Optional[str] = OMIT,
        acoustid_id: typing.Optional[str] = OMIT,
        bpm_confidence: typing.Optional[float] = OMIT,
        key_confidence: typing.Optional[float] = OMIT,
        beats: typing.Optional[str] = OMIT,
        downbeats: typing.Optional[str] = OMIT,
        chord_progression: typing.Optional[str] = OMIT,
        structure_segments: typing.Optional[str] = OMIT,
        dsp_analyzed_at: typing.Optional[str] = OMIT,
        sha256: typing.Optional[str] = OMIT,
        field_versions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        `id`, `userId` and `filepath` are stripped from the body.

        Parameters
        ----------
        id_ : int
            Numeric track id; non-numeric values answer 404.

        id : typing.Optional[int]

        user_id : typing.Optional[str]

        filepath : typing.Optional[str]

        filename : typing.Optional[str]

        artist : typing.Optional[str]

        title : typing.Optional[str]

        album : typing.Optional[str]

        remix : typing.Optional[str]

        label : typing.Optional[str]

        bpm : typing.Optional[float]

        key_camelot : typing.Optional[str]

        key_musical : typing.Optional[str]

        duration : typing.Optional[int]

        energy : typing.Optional[int]

        genre : typing.Optional[str]

        subgenre : typing.Optional[str]

        mood : typing.Optional[str]

        color : typing.Optional[str]

        vocal_type : typing.Optional[str]

        set_position : typing.Optional[str]

        mixability : typing.Optional[int]

        is_processed : typing.Optional[bool]

        file_size : typing.Optional[int]

        format : typing.Optional[str]

        bitrate : typing.Optional[int]

        sample_rate : typing.Optional[int]

        added_at : typing.Optional[str]

        analyzed_at : typing.Optional[str]

        rating : typing.Optional[int]

        is_favorite : typing.Optional[bool]

        tags : typing.Optional[str]
            JSON-encoded string array.

        artwork_url : typing.Optional[str]

        musicbrainz_id : typing.Optional[str]

        release_mbid : typing.Optional[str]

        isrc : typing.Optional[str]

        year : typing.Optional[int]

        comment : typing.Optional[str]

        lyrics : typing.Optional[str]

        synced_lyrics : typing.Optional[str]

        is_hidden : typing.Optional[bool]

        source_url : typing.Optional[str]

        source_platform : typing.Optional[str]

        source_id : typing.Optional[str]

        related_track_id : typing.Optional[int]

        device_id : typing.Optional[str]

        is_offline_available : typing.Optional[bool]

        stems_status : typing.Optional[str]

        stems_vocals_path : typing.Optional[str]

        stems_drums_path : typing.Optional[str]

        stems_bass_path : typing.Optional[str]

        stems_melody_path : typing.Optional[str]

        stems_analyzed_at : typing.Optional[str]

        stems_model : typing.Optional[str]

        stems_error : typing.Optional[str]

        loudness_lufs : typing.Optional[float]

        loudness_true_peak_dbfs : typing.Optional[float]

        loudness_range_lu : typing.Optional[float]

        acoustid_fingerprint : typing.Optional[str]

        acoustid_id : typing.Optional[str]

        bpm_confidence : typing.Optional[float]

        key_confidence : typing.Optional[float]

        beats : typing.Optional[str]
            JSON-encoded number array.

        downbeats : typing.Optional[str]
            JSON-encoded number array.

        chord_progression : typing.Optional[str]
            JSON-encoded array.

        structure_segments : typing.Optional[str]
            JSON-encoded array.

        dsp_analyzed_at : typing.Optional[str]

        sha256 : typing.Optional[str]

        field_versions : typing.Optional[str]
            JSON-encoded map of column to ISO-8601 timestamp.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.update_track(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_track(
            id_,
            id=id,
            user_id=user_id,
            filepath=filepath,
            filename=filename,
            artist=artist,
            title=title,
            album=album,
            remix=remix,
            label=label,
            bpm=bpm,
            key_camelot=key_camelot,
            key_musical=key_musical,
            duration=duration,
            energy=energy,
            genre=genre,
            subgenre=subgenre,
            mood=mood,
            color=color,
            vocal_type=vocal_type,
            set_position=set_position,
            mixability=mixability,
            is_processed=is_processed,
            file_size=file_size,
            format=format,
            bitrate=bitrate,
            sample_rate=sample_rate,
            added_at=added_at,
            analyzed_at=analyzed_at,
            rating=rating,
            is_favorite=is_favorite,
            tags=tags,
            artwork_url=artwork_url,
            musicbrainz_id=musicbrainz_id,
            release_mbid=release_mbid,
            isrc=isrc,
            year=year,
            comment=comment,
            lyrics=lyrics,
            synced_lyrics=synced_lyrics,
            is_hidden=is_hidden,
            source_url=source_url,
            source_platform=source_platform,
            source_id=source_id,
            related_track_id=related_track_id,
            device_id=device_id,
            is_offline_available=is_offline_available,
            stems_status=stems_status,
            stems_vocals_path=stems_vocals_path,
            stems_drums_path=stems_drums_path,
            stems_bass_path=stems_bass_path,
            stems_melody_path=stems_melody_path,
            stems_analyzed_at=stems_analyzed_at,
            stems_model=stems_model,
            stems_error=stems_error,
            loudness_lufs=loudness_lufs,
            loudness_true_peak_dbfs=loudness_true_peak_dbfs,
            loudness_range_lu=loudness_range_lu,
            acoustid_fingerprint=acoustid_fingerprint,
            acoustid_id=acoustid_id,
            bpm_confidence=bpm_confidence,
            key_confidence=key_confidence,
            beats=beats,
            downbeats=downbeats,
            chord_progression=chord_progression,
            structure_segments=structure_segments,
            dsp_analyzed_at=dsp_analyzed_at,
            sha256=sha256,
            field_versions=field_versions,
            request_options=request_options,
        )
        return _response.data

    async def toggle_track_favorite(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryToggleTrackFavoriteResponse:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryToggleTrackFavoriteResponse
            New favourite state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.toggle_track_favorite(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.toggle_track_favorite(id, request_options=request_options)
        return _response.data

    async def set_track_rating(
        self, id: int, *, rating: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        rating : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.set_track_rating(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_track_rating(id, rating=rating, request_options=request_options)
        return _response.data

    async def set_track_tags(
        self, id: int, *, tags: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        tags : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.set_track_tags(
                id=1,
                tags=["tags"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_track_tags(id, tags=tags, request_options=request_options)
        return _response.data

    async def hide_tracks(
        self,
        *,
        ids: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryHideTracksResponse:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[int]]

        hidden : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryHideTracksResponse
            Number of affected rows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.hide_tracks()


        asyncio.run(main())
        """
        _response = await self._raw_client.hide_tracks(ids=ids, hidden=hidden, request_options=request_options)
        return _response.data

    async def ingest_tracks(
        self,
        *,
        tracks: typing.Optional[typing.Sequence[Track]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryIngestTracksResponse:
        """
        Idempotent on `(user_id, filepath)`. Rows without `filepath` or `filename` are skipped. Body limit 64 MB.

        Parameters
        ----------
        tracks : typing.Optional[typing.Sequence[Track]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryIngestTracksResponse
            Ingest summary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.ingest_tracks()


        asyncio.run(main())
        """
        _response = await self._raw_client.ingest_tracks(tracks=tracks, request_options=request_options)
        return _response.data

    async def list_genres(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListGenresResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListGenresResponse
            Genres

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_genres()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_genres(request_options=request_options)
        return _response.data

    async def list_keys(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListKeysResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListKeysResponse
            Keys

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_keys(request_options=request_options)
        return _response.data

    async def list_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryListTagsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListTagsResponse
            Tags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tags(request_options=request_options)
        return _response.data

    async def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryStats:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryStats
            Statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.get_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats(request_options=request_options)
        return _response.data

    async def list_drives(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListDrivesResponse
            Drives

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_drives()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_drives(request_options=request_options)
        return _response.data

    async def watch_drives(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Events: `drives` (AnnotatedDrive[]), `ping` (`{}`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            response = client.library.watch_drives()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.watch_drives(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def clean_rekordbox_drive(
        self,
        *,
        drive: str,
        include_one_library: typing.Optional[bool] = OMIT,
        include_contents: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCleanRekordboxDriveResponse:
        """
        Parameters
        ----------
        drive : str
            Absolute path.

        include_one_library : typing.Optional[bool]

        include_contents : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCleanRekordboxDriveResponse
            Clean result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.clean_rekordbox_drive(
                drive="drive",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clean_rekordbox_drive(
            drive=drive,
            include_one_library=include_one_library,
            include_contents=include_contents,
            request_options=request_options,
        )
        return _response.data

    async def usb_copy(
        self,
        *,
        track_ids: typing.Sequence[int],
        destination: str,
        music_subdir: typing.Optional[str] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryUsbCopyResponse:
        """
        Streams progress as SSE unless `stream` is false.

        Parameters
        ----------
        track_ids : typing.Sequence[int]

        destination : str
            Absolute path.

        music_subdir : typing.Optional[str]

        stream : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryUsbCopyResponse
            SSE progress (events `start`, `progress`, `done`) or a JSON summary when `stream` is false

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.usb_copy(
                track_ids=[1],
                destination="destination",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.usb_copy(
            track_ids=track_ids,
            destination=destination,
            music_subdir=music_subdir,
            stream=stream,
            request_options=request_options,
        )
        return _response.data

    async def rekordbox_export(
        self,
        *,
        destination: str,
        track_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        playlist_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        auto_crates: typing.Optional[typing.Sequence[LibraryRekordboxExportRequestAutoCratesItem]] = OMIT,
        transcode: typing.Optional[LibraryRekordboxExportRequestTranscode] = OMIT,
        write_anlz: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[str]:
        """
        SSE. Events: `start` (`{tracks, playlists, destination}`), one event per exporter stage, `error` (`{error}`), `done` (`{}`).

        Parameters
        ----------
        destination : str
            Absolute path.

        track_ids : typing.Optional[typing.Sequence[int]]

        playlist_ids : typing.Optional[typing.Sequence[int]]

        auto_crates : typing.Optional[typing.Sequence[LibraryRekordboxExportRequestAutoCratesItem]]

        transcode : typing.Optional[LibraryRekordboxExportRequestTranscode]

        write_anlz : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            response = client.library.rekordbox_export(
                destination="destination",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.rekordbox_export(
            destination=destination,
            track_ids=track_ids,
            playlist_ids=playlist_ids,
            auto_crates=auto_crates,
            transcode=transcode,
            write_anlz=write_anlz,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_saved_drives(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListSavedDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListSavedDrivesResponse
            Saved drives

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_saved_drives()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_saved_drives(request_options=request_options)
        return _response.data

    async def save_drive(
        self,
        *,
        path: str,
        label: str,
        type: typing.Optional[str] = OMIT,
        format: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibrarySaveDriveResponse:
        """
        Parameters
        ----------
        path : str

        label : str

        type : typing.Optional[str]

        format : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibrarySaveDriveResponse
            Saved drive

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.save_drive(
                path="path",
                label="label",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_drive(
            path=path, label=label, type=type, format=format, request_options=request_options
        )
        return _response.data

    async def delete_saved_drive(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.delete_saved_drive(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_saved_drive(id, request_options=request_options)
        return _response.data

    async def list_scan_logs(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListScanLogsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListScanLogsResponse
            Logs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_scan_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_scan_logs(limit=limit, request_options=request_options)
        return _response.data

    async def list_playlists(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListPlaylistsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListPlaylistsResponse
            Playlists

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_playlists()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_playlists(request_options=request_options)
        return _response.data

    async def create_playlist(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCreatePlaylistResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCreatePlaylistResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.create_playlist(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_playlist(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_playlist(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.delete_playlist(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_playlist(id, request_options=request_options)
        return _response.data

    async def update_playlist(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.update_playlist(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_playlist(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def list_playlist_tracks(
        self,
        id: int,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryListPlaylistTracksResponse:
        """
        Parameters
        ----------
        id : int

        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListPlaylistTracksResponse
            Page of tracks

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_playlist_tracks(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_playlist_tracks(
            id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def add_playlist_tracks(
        self,
        id: int,
        *,
        track_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAddPlaylistTracksResponse:
        """
        Deduplicated; only tracks owned by the user are added.

        Parameters
        ----------
        id : int

        track_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAddPlaylistTracksResponse
            Number added

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.add_playlist_tracks(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_playlist_tracks(id, track_ids=track_ids, request_options=request_options)
        return _response.data

    async def remove_playlist_track(
        self, id: int, track_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : int

        track_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.remove_playlist_track(
                id=1,
                track_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_playlist_track(id, track_id, request_options=request_options)
        return _response.data

    async def reorder_playlist(
        self, id: int, *, track_ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryReorderPlaylistResponse:
        """
        Parameters
        ----------
        id : int

        track_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryReorderPlaylistResponse
            Reordered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.reorder_playlist(
                id=1,
                track_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_playlist(id, track_ids=track_ids, request_options=request_options)
        return _response.data

    async def list_downloads(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryListDownloadsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryListDownloadsResponse
            Downloads

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.list_downloads()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_downloads(limit=limit, request_options=request_options)
        return _response.data

    async def create_download(
        self,
        *,
        url: str,
        id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        artist: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        thumbnail: typing.Optional[str] = OMIT,
        extractor: typing.Optional[str] = OMIT,
        file_path: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        format: typing.Optional[str] = OMIT,
        quality: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        track_id: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        downloaded_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCreateDownloadResponse:
        """
        Parameters
        ----------
        url : str

        id : typing.Optional[int]

        user_id : typing.Optional[str]

        title : typing.Optional[str]

        artist : typing.Optional[str]

        duration : typing.Optional[int]

        thumbnail : typing.Optional[str]

        extractor : typing.Optional[str]

        file_path : typing.Optional[str]

        file_size : typing.Optional[int]

        format : typing.Optional[str]

        quality : typing.Optional[str]

        status : typing.Optional[str]

        track_id : typing.Optional[int]

        error : typing.Optional[str]

        downloaded_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCreateDownloadResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.create_download(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_download(
            url=url,
            id=id,
            user_id=user_id,
            title=title,
            artist=artist,
            duration=duration,
            thumbnail=thumbnail,
            extractor=extractor,
            file_path=file_path,
            file_size=file_size,
            format=format,
            quality=quality,
            status=status,
            track_id=track_id,
            error=error,
            downloaded_at=downloaded_at,
            request_options=request_options,
        )
        return _response.data

    async def analyze_tracks(
        self,
        *,
        track_ids: typing.Sequence[int],
        options: typing.Optional[AnalyzeOptions] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        batch_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeTracksResponse:
        """
        Parameters
        ----------
        track_ids : typing.Sequence[int]

        options : typing.Optional[AnalyzeOptions]

        batch_id : typing.Optional[str]

        batch_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeTracksResponse
            Enqueued jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_tracks(
                track_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_tracks(
            track_ids=track_ids,
            options=options,
            batch_id=batch_id,
            batch_label=batch_label,
            request_options=request_options,
        )
        return _response.data

    async def analyze_status(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AnalyzerStatus:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Epoch milliseconds; adds `finishedSince`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerStatus
            Snapshot

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_status(since=since, request_options=request_options)
        return _response.data

    async def analyze_batches(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeBatchesResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeBatchesResponse
            Batches

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_batches()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_batches(limit=limit, request_options=request_options)
        return _response.data

    async def analyze_resync(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeResyncResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeResyncResponse
            Queue counts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_resync()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_resync(request_options=request_options)
        return _response.data

    async def analyze_get_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeGetJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeGetJobResponse
            Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_get_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_get_job(id, request_options=request_options)
        return _response.data

    async def analyze_cancel_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeCancelJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeCancelJobResponse
            Whether a job was cancelled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_cancel_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_cancel_job(id, request_options=request_options)
        return _response.data

    async def analyze_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeCancelBatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeCancelBatchResponse
            Number cancelled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_cancel_batch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_cancel_batch(batch_id, request_options=request_options)
        return _response.data

    async def analyze_retry_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryJobResponse
            New job reference

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_retry_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_retry_job(id, request_options=request_options)
        return _response.data

    async def analyze_clear_queue(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeClearQueueResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeClearQueueResponse
            Removed count

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_clear_queue()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_clear_queue(category=category, request_options=request_options)
        return _response.data

    async def analyze_pause(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzePauseResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzePauseResponse
            Paused

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_pause()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_pause(category=category, request_options=request_options)
        return _response.data

    async def analyze_resume(
        self,
        *,
        category: typing.Optional[CategoryOrAll] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeResumeResponse:
        """
        Parameters
        ----------
        category : typing.Optional[CategoryOrAll]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeResumeResponse
            Resumed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_resume()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_resume(category=category, request_options=request_options)
        return _response.data

    async def analyze_remove_completed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRemoveCompletedResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRemoveCompletedResponse
            Whether an entry was removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_remove_completed(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_remove_completed(id, request_options=request_options)
        return _response.data

    async def analyze_clear_completed(
        self,
        *,
        filter: typing.Optional[LibraryAnalyzeClearCompletedRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeClearCompletedResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[LibraryAnalyzeClearCompletedRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeClearCompletedResponse
            Removed count

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_clear_completed()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_clear_completed(filter=filter, request_options=request_options)
        return _response.data

    async def analyze_retry_failed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryFailedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryFailedResponse
            Enqueued jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_retry_failed()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_retry_failed(request_options=request_options)
        return _response.data

    async def analyze_retry_all_failed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRetryAllFailedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRetryAllFailedResponse
            Counts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_retry_all_failed()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_retry_all_failed(request_options=request_options)
        return _response.data

    async def analyze_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> AnalyzerHealthReport:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerHealthReport
            Health report

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_health(request_options=request_options)
        return _response.data

    async def analyze_gpu_install(
        self,
        *,
        target: typing.Optional[LibraryAnalyzeGpuInstallRequestTarget] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeGpuInstallResponse:
        """
        Parameters
        ----------
        target : typing.Optional[LibraryAnalyzeGpuInstallRequestTarget]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeGpuInstallResponse
            Install result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_gpu_install()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_gpu_install(target=target, request_options=request_options)
        return _response.data

    async def analyze_restart(
        self, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryAnalyzeRestartResponse:
        """
        Parameters
        ----------
        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeRestartResponse
            Restarted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_restart()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_restart(force=force, request_options=request_options)
        return _response.data

    async def analyze_logs(
        self,
        *,
        since: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryAnalyzeLogsResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryAnalyzeLogsResponse
            Log entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.analyze_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_logs(since=since, limit=limit, request_options=request_options)
        return _response.data

    async def get_track_audio(
        self, id: int, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Whole file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.get_track_audio(
                id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_track_audio(id, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_stem(
        self,
        track_id: int,
        stem: str,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Supports HTTP Range.

        Parameters
        ----------
        track_id : int

        stem : str
            File name such as `vocals.wav`, `drums.wav`, `bass.wav`, `other.wav`.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Whole file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.get_stem(
                track_id=1,
                stem="stem",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_stem(track_id, stem, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_track_peaks(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Binary Int16 little-endian, interleaved `[min, max]` pairs.

        Parameters
        ----------
        id : int
            Numeric track id; non-numeric values answer 404.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Peaks sidecar

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.library.get_track_peaks(
                id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_track_peaks(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
