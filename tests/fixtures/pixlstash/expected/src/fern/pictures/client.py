

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.apply_scores_response import ApplyScoresResponse
from ..types.export_start_response import ExportStartResponse
from ..types.export_status_response import ExportStatusResponse
from ..types.face_likeness_match_response import FaceLikenessMatchResponse
from ..types.grid_picture import GridPicture
from ..types.image_likeness_match_response import ImageLikenessMatchResponse
from ..types.import_start_response import ImportStartResponse
from ..types.import_status_response import ImportStatusResponse
from ..types.picture_count_response import PictureCountResponse
from ..types.picture_delete_response import PictureDeleteResponse
from ..types.picture_full_metadata_response import PictureFullMetadataResponse
from ..types.picture_metadata_response import PictureMetadataResponse
from ..types.picture_patch_response import PicturePatchResponse
from ..types.scrapheap_delete_response import ScrapheapDeleteResponse
from ..types.scrapheap_restore_response import ScrapheapRestoreResponse
from ..types.set_project_for_pictures_response import SetProjectForPicturesResponse
from ..types.sort_mechanism_response import SortMechanismResponse
from ..types.stream_pictures_response import StreamPicturesResponse
from .raw_client import AsyncRawPicturesClient, RawPicturesClient


OMIT = typing.cast(typing.Any, ...)


class PicturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPicturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPicturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPicturesClient
        """
        return self._raw_client

    def list_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GridPicture]:
        """
        Lists pictures with filtering, sort, pagination, and optional grid field projection.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism. One of: DATE, IMPORTED_AT, SCORE, SMART_SCORE, IMAGE_SIZE, TEXT_CONTENT, CHARACTER_LIKENESS. Omit for natural (id) order.

        descending : typing.Optional[bool]
            Sort direction; true = newest/highest first.

        offset : typing.Optional[int]
            Number of rows to skip (pagination).

        limit : typing.Optional[int]
            Maximum rows to return.

        fields : typing.Optional[str]
            Field projection: 'grid' for the minimal grid set, a comma-separated field list, or omit for full metadata.

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GridPicture]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.list_pictures(
            sort="DATE",
            limit=200,
            fields="grid",
        )
        """
        _response = self._raw_client.list_pictures(
            sort=sort,
            descending=descending,
            offset=offset,
            limit=limit,
            fields=fields,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_pictures_sort_mechanisms(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SortMechanismResponse]:
        """
        Returns all available sorting keys and direction semantics supported by picture listing and search endpoints.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SortMechanismResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.get_pictures_sort_mechanisms()
        """
        _response = self._raw_client.get_pictures_sort_mechanisms(request_options=request_options)
        return _response.data

    def get_thumbnail(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns a WebP thumbnail for a picture id, generating and caching it on demand when needed.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.get_thumbnail(
            id=1,
        )
        """
        with self._raw_client.get_thumbnail(id, request_options=request_options) as r:
            yield from r.data

    def get_thumbnails(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns thumbnail URLs and mapped face/hand overlays for a list of picture ids, including penalised-tag hints.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.get_thumbnails(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.get_thumbnails(request=request, request_options=request_options)
        return _response.data

    def export_pictures_zip(
        self,
        *,
        query: typing.Optional[str] = None,
        set_id: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        caption_mode: typing.Optional[str] = None,
        include_character_name: typing.Optional[bool] = None,
        use_original_file_names: typing.Optional[bool] = None,
        resolution: typing.Optional[str] = None,
        export_type: typing.Optional[str] = None,
        tag_format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportStartResponse:
        """
        Queues an asynchronous export task and returns a task id for polling status and downloading the generated archive.

        Parameters
        ----------
        query : typing.Optional[str]

        set_id : typing.Optional[int]

        threshold : typing.Optional[float]

        caption_mode : typing.Optional[str]

        include_character_name : typing.Optional[bool]

        use_original_file_names : typing.Optional[bool]

        resolution : typing.Optional[str]

        export_type : typing.Optional[str]

        tag_format : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportStartResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.export_pictures_zip()
        """
        _response = self._raw_client.export_pictures_zip(
            query=query,
            set_id=set_id,
            threshold=threshold,
            caption_mode=caption_mode,
            include_character_name=include_character_name,
            use_original_file_names=use_original_file_names,
            resolution=resolution,
            export_type=export_type,
            tag_format=tag_format,
            request_options=request_options,
        )
        return _response.data

    def export_status(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ExportStatusResponse:
        """
        Returns current progress for an export task id, including completion state and download URL when ready.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.export_status(
            task_id="task_id",
        )
        """
        _response = self._raw_client.export_status(task_id=task_id, request_options=request_options)
        return _response.data

    def download_export(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Downloads the generated export file for a completed task id.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.download_export(
            task_id="1",
        )
        """
        _response = self._raw_client.download_export(task_id, request_options=request_options)
        return _response.data

    def search_pictures(
        self,
        *,
        query: str,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PictureMetadataResponse]:
        """
        Performs semantic text search across pictures with optional sort, filtering, and candidate scoping.

        Parameters
        ----------
        query : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PictureMetadataResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.search_pictures(
            query="query",
        )
        """
        _response = self._raw_client.search_pictures(
            query=query, offset=offset, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    def search_by_image_likeness(
        self,
        *,
        source_picture_id: typing.Optional[int] = None,
        source_picture_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        character_id: typing.Optional[str] = None,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ImageLikenessMatchResponse]:
        """
        Upload one or more images and retrieve vault pictures ranked by visual similarity (cosine similarity on CLIP embeddings).

        When multiple query images are provided, per-candidate scores from each image are combined using the ``combine`` strategy before ranking.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar pictures.
        - `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only pictures with a pre-computed image embedding are considered.

        Parameters
        ----------
        source_picture_id : typing.Optional[int]
            Use the stored embedding of this picture ID as the query (single ID, kept for backward compatibility).

        source_picture_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Use the stored embeddings of these picture IDs as the query. When multiple IDs are supplied results are ranked by the minimum similarity across all sources.

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum cosine similarity required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        project_id : typing.Optional[str]
            Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').

        set_id : typing.Optional[str]
            Filter to pictures in a specific set.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter to pictures in multiple sets.

        set_mode : typing.Optional[str]
            How to combine set filters: union, intersection, difference, xor.

        character_id : typing.Optional[str]
            Filter to pictures containing a specific character (numeric ID).

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImageLikenessMatchResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.search_by_image_likeness()
        """
        _response = self._raw_client.search_by_image_likeness(
            source_picture_id=source_picture_id,
            source_picture_ids=source_picture_ids,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            project_id=project_id,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            character_id=character_id,
            files=files,
            request_options=request_options,
        )
        return _response.data

    def search_by_face_likeness(
        self,
        *,
        source_picture_id: typing.Optional[int] = None,
        source_face_id: typing.Optional[int] = None,
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        character_id: typing.Optional[str] = None,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FaceLikenessMatchResponse]:
        """
        Upload one or more images and retrieve vault pictures ranked by face similarity (cosine similarity on InsightFace ArcFace embeddings).

        The most prominent face (largest bounding box) in each uploaded image is used as the query.  For each candidate picture the score is the **best-matching face** it contains, so pictures where the queried person appears alongside others are still found accurately.

        When multiple query images are provided, per-picture scores from each image are combined using the ``combine`` strategy before ranking.  Images with no detectable face are skipped; returns 422 when no face is detected in any image.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar pictures.
        - `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only pictures that contain at least one pre-computed face embedding are considered.

        Parameters
        ----------
        source_picture_id : typing.Optional[int]
            Use the stored ArcFace embedding(s) of this picture ID as the query instead of uploading a file.

        source_face_id : typing.Optional[int]
            Use the stored ArcFace embedding of this specific face ID as the query.

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum similarity score required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        project_id : typing.Optional[str]
            Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').

        set_id : typing.Optional[str]
            Filter to pictures in a specific set.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter to pictures in multiple sets.

        set_mode : typing.Optional[str]
            How to combine set filters: union, intersection, difference, xor.

        character_id : typing.Optional[str]
            Filter to pictures containing a specific character (numeric ID).

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FaceLikenessMatchResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.search_by_face_likeness()
        """
        _response = self._raw_client.search_by_face_likeness(
            source_picture_id=source_picture_id,
            source_face_id=source_face_id,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            project_id=project_id,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            character_id=character_id,
            files=files,
            request_options=request_options,
        )
        return _response.data

    def import_pictures(
        self,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportStartResponse:
        """
        Starts an asynchronous import of uploaded image/video files (or zip contents) and returns a task id.

        Parameters
        ----------
        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        project_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportStartResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.import_pictures()
        """
        _response = self._raw_client.import_pictures(file=file, project_id=project_id, request_options=request_options)
        return _response.data

    def import_status(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportStatusResponse:
        """
        Returns progress and result information for a previously started import task.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.import_status(
            task_id="task_id",
        )
        """
        _response = self._raw_client.import_status(task_id=task_id, request_options=request_options)
        return _response.data

    def set_project_for_pictures(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SetProjectForPicturesResponse:
        """
        Assigns, removes, or clears project association for a batch of pictures.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetProjectForPicturesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.set_project_for_pictures(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_project_for_pictures(request=request, request_options=request_options)
        return _response.data

    def apply_scores_for_pictures(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ApplyScoresResponse:
        """
        Applies 0-5 manual scores to multiple pictures in one request while optionally enforcing only-unscored updates.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyScoresResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.apply_scores_for_pictures(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.apply_scores_for_pictures(request=request, request_options=request_options)
        return _response.data

    def get_picture(
        self, id: str, ext: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Streams the original media file for a picture id when the requested extension matches the stored format.

        Parameters
        ----------
        id : str

        ext : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.get_picture(
            id="id",
            ext="ext",
        )
        """
        with self._raw_client.get_picture(id, ext, request_options=request_options) as r:
            yield from r.data

    def get_picture_metadata(
        self,
        id: str,
        *,
        smart_score: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureFullMetadataResponse:
        """
        Returns metadata, tags, and optional smart score for a single picture, including embedded file metadata when available.

        Parameters
        ----------
        id : str

        smart_score : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureFullMetadataResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.get_picture_metadata(
            id="1",
        )
        """
        _response = self._raw_client.get_picture_metadata(id, smart_score=smart_score, request_options=request_options)
        return _response.data

    def delete_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureDeleteResponse:
        """
        Soft-deletes a picture by marking it deleted, making it appear in scrapheap views.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.delete_picture(
            id="1",
        )
        """
        _response = self._raw_client.delete_picture(id, request_options=request_options)
        return _response.data

    def patch_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PicturePatchResponse:
        """
        Updates mutable picture fields from query/body parameters, including tag replacement when provided.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PicturePatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.patch_picture(
            id="1",
        )
        """
        _response = self._raw_client.patch_picture(id, request_options=request_options)
        return _response.data

    def restore_scrapheap(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapheapRestoreResponse:
        """
        Restores deleted pictures from scrapheap, either all deleted pictures or a provided picture id subset.

        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapheapRestoreResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.restore_scrapheap(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.restore_scrapheap(request=request, request_options=request_options)
        return _response.data

    def delete_scrapheap_selection(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapheapDeleteResponse:
        """
        Permanently removes deleted pictures from database and disk for provided ids or for all scrapheap items when omitted.

        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapheapDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.delete_scrapheap_selection(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.delete_scrapheap_selection(request=request, request_options=request_options)
        return _response.data

    def stream_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        offset: typing.Optional[int] = None,
        batch_limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        grid_lite: typing.Optional[bool] = None,
        stack_leaders_only: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamPicturesResponse:
        """
        Fetches a single batch of pictures and reports completion via an explicit `done` flag derived from the underlying SQL row count (not the post-filter row count). Callers paginate by passing the returned `next_offset` until `done` is true.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism (see /pictures). Omit for natural order.

        descending : typing.Optional[bool]
            Sort direction; true = newest/highest first.

        offset : typing.Optional[int]
            Row offset for this batch (use next_offset).

        batch_limit : typing.Optional[int]
            Rows per batch (1-5000).

        fields : typing.Optional[str]
            Field projection: 'grid', a comma list, or omit.

        grid_lite : typing.Optional[bool]
            When `fields=grid`, omit high-cardinality string fields such as `file_path` to reduce payload size for streaming.

        stack_leaders_only : typing.Optional[bool]
            Collapse stacks to their leader only.

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamPicturesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.stream_pictures(
            sort="DATE",
            batch_limit=1000,
            fields="grid",
        )
        """
        _response = self._raw_client.stream_pictures(
            sort=sort,
            descending=descending,
            offset=offset,
            batch_limit=batch_limit,
            fields=fields,
            grid_lite=grid_lite,
            stack_leaders_only=stack_leaders_only,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        stack_leaders_only: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureCountResponse:
        """
        Returns the total number of pictures matching the same filter set used by `/pictures` and `/pictures/stream`.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism; only affects whether a count is computable (CHARACTER_LIKENESS returns null).

        descending : typing.Optional[bool]
            Unused for counting; accepted for parity with /pictures.

        fields : typing.Optional[str]
            Unused for counting; accepted for parity.

        stack_leaders_only : typing.Optional[bool]
            Count stacks as one (their leader).

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureCountResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pictures.count_pictures(
            sort="DATE",
        )
        """
        _response = self._raw_client.count_pictures(
            sort=sort,
            descending=descending,
            fields=fields,
            stack_leaders_only=stack_leaders_only,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data


class AsyncPicturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPicturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPicturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPicturesClient
        """
        return self._raw_client

    async def list_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GridPicture]:
        """
        Lists pictures with filtering, sort, pagination, and optional grid field projection.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism. One of: DATE, IMPORTED_AT, SCORE, SMART_SCORE, IMAGE_SIZE, TEXT_CONTENT, CHARACTER_LIKENESS. Omit for natural (id) order.

        descending : typing.Optional[bool]
            Sort direction; true = newest/highest first.

        offset : typing.Optional[int]
            Number of rows to skip (pagination).

        limit : typing.Optional[int]
            Maximum rows to return.

        fields : typing.Optional[str]
            Field projection: 'grid' for the minimal grid set, a comma-separated field list, or omit for full metadata.

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GridPicture]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.list_pictures(
                sort="DATE",
                limit=200,
                fields="grid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_pictures(
            sort=sort,
            descending=descending,
            offset=offset,
            limit=limit,
            fields=fields,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_pictures_sort_mechanisms(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SortMechanismResponse]:
        """
        Returns all available sorting keys and direction semantics supported by picture listing and search endpoints.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SortMechanismResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.get_pictures_sort_mechanisms()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pictures_sort_mechanisms(request_options=request_options)
        return _response.data

    async def get_thumbnail(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns a WebP thumbnail for a picture id, generating and caching it on demand when needed.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.get_thumbnail(
                id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_thumbnail(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_thumbnails(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns thumbnail URLs and mapped face/hand overlays for a list of picture ids, including penalised-tag hints.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.get_thumbnails(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thumbnails(request=request, request_options=request_options)
        return _response.data

    async def export_pictures_zip(
        self,
        *,
        query: typing.Optional[str] = None,
        set_id: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        caption_mode: typing.Optional[str] = None,
        include_character_name: typing.Optional[bool] = None,
        use_original_file_names: typing.Optional[bool] = None,
        resolution: typing.Optional[str] = None,
        export_type: typing.Optional[str] = None,
        tag_format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportStartResponse:
        """
        Queues an asynchronous export task and returns a task id for polling status and downloading the generated archive.

        Parameters
        ----------
        query : typing.Optional[str]

        set_id : typing.Optional[int]

        threshold : typing.Optional[float]

        caption_mode : typing.Optional[str]

        include_character_name : typing.Optional[bool]

        use_original_file_names : typing.Optional[bool]

        resolution : typing.Optional[str]

        export_type : typing.Optional[str]

        tag_format : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportStartResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.export_pictures_zip()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_pictures_zip(
            query=query,
            set_id=set_id,
            threshold=threshold,
            caption_mode=caption_mode,
            include_character_name=include_character_name,
            use_original_file_names=use_original_file_names,
            resolution=resolution,
            export_type=export_type,
            tag_format=tag_format,
            request_options=request_options,
        )
        return _response.data

    async def export_status(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ExportStatusResponse:
        """
        Returns current progress for an export task id, including completion state and download URL when ready.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.export_status(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_status(task_id=task_id, request_options=request_options)
        return _response.data

    async def download_export(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Downloads the generated export file for a completed task id.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.download_export(
                task_id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_export(task_id, request_options=request_options)
        return _response.data

    async def search_pictures(
        self,
        *,
        query: str,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PictureMetadataResponse]:
        """
        Performs semantic text search across pictures with optional sort, filtering, and candidate scoping.

        Parameters
        ----------
        query : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PictureMetadataResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.search_pictures(
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_pictures(
            query=query, offset=offset, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    async def search_by_image_likeness(
        self,
        *,
        source_picture_id: typing.Optional[int] = None,
        source_picture_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        character_id: typing.Optional[str] = None,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ImageLikenessMatchResponse]:
        """
        Upload one or more images and retrieve vault pictures ranked by visual similarity (cosine similarity on CLIP embeddings).

        When multiple query images are provided, per-candidate scores from each image are combined using the ``combine`` strategy before ranking.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar pictures.
        - `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only pictures with a pre-computed image embedding are considered.

        Parameters
        ----------
        source_picture_id : typing.Optional[int]
            Use the stored embedding of this picture ID as the query (single ID, kept for backward compatibility).

        source_picture_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Use the stored embeddings of these picture IDs as the query. When multiple IDs are supplied results are ranked by the minimum similarity across all sources.

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum cosine similarity required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        project_id : typing.Optional[str]
            Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').

        set_id : typing.Optional[str]
            Filter to pictures in a specific set.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter to pictures in multiple sets.

        set_mode : typing.Optional[str]
            How to combine set filters: union, intersection, difference, xor.

        character_id : typing.Optional[str]
            Filter to pictures containing a specific character (numeric ID).

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImageLikenessMatchResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.search_by_image_likeness()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_by_image_likeness(
            source_picture_id=source_picture_id,
            source_picture_ids=source_picture_ids,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            project_id=project_id,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            character_id=character_id,
            files=files,
            request_options=request_options,
        )
        return _response.data

    async def search_by_face_likeness(
        self,
        *,
        source_picture_id: typing.Optional[int] = None,
        source_face_id: typing.Optional[int] = None,
        top_n: typing.Optional[int] = None,
        pool_m: typing.Optional[int] = None,
        random: typing.Optional[bool] = None,
        threshold: typing.Optional[float] = None,
        combine: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        character_id: typing.Optional[str] = None,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FaceLikenessMatchResponse]:
        """
        Upload one or more images and retrieve vault pictures ranked by face similarity (cosine similarity on InsightFace ArcFace embeddings).

        The most prominent face (largest bounding box) in each uploaded image is used as the query.  For each candidate picture the score is the **best-matching face** it contains, so pictures where the queried person appears alongside others are still found accurately.

        When multiple query images are provided, per-picture scores from each image are combined using the ``combine`` strategy before ranking.  Images with no detectable face are skipped; returns 422 when no face is detected in any image.

        **Combine modes**
        - `mean` (default): arithmetic mean across query images.
        - `max`: best match to any query image.
        - `min`: must match all query images.
        - `harmonic_mean`: emphasises the worst-matching query.
        - `geometric_mean`: product-like balance.

        **Random modes**
        - `random=false` (default): returns the top `top_n` most similar pictures.
        - `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

        Results are ordered by descending similarity score. Only pictures that contain at least one pre-computed face embedding are considered.

        Parameters
        ----------
        source_picture_id : typing.Optional[int]
            Use the stored ArcFace embedding(s) of this picture ID as the query instead of uploading a file.

        source_face_id : typing.Optional[int]
            Use the stored ArcFace embedding of this specific face ID as the query.

        top_n : typing.Optional[int]
            Maximum number of results to return.

        pool_m : typing.Optional[int]
            Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.

        random : typing.Optional[bool]
            When true, return a random sample from the top-M pool.

        threshold : typing.Optional[float]
            Minimum similarity score required to include a result.

        combine : typing.Optional[str]
            How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.

        project_id : typing.Optional[str]
            Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').

        set_id : typing.Optional[str]
            Filter to pictures in a specific set.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter to pictures in multiple sets.

        set_mode : typing.Optional[str]
            How to combine set filters: union, intersection, difference, xor.

        character_id : typing.Optional[str]
            Filter to pictures containing a specific character (numeric ID).

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FaceLikenessMatchResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.search_by_face_likeness()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_by_face_likeness(
            source_picture_id=source_picture_id,
            source_face_id=source_face_id,
            top_n=top_n,
            pool_m=pool_m,
            random=random,
            threshold=threshold,
            combine=combine,
            project_id=project_id,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            character_id=character_id,
            files=files,
            request_options=request_options,
        )
        return _response.data

    async def import_pictures(
        self,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportStartResponse:
        """
        Starts an asynchronous import of uploaded image/video files (or zip contents) and returns a task id.

        Parameters
        ----------
        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        project_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportStartResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.import_pictures()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_pictures(
            file=file, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def import_status(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportStatusResponse:
        """
        Returns progress and result information for a previously started import task.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.import_status(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_status(task_id=task_id, request_options=request_options)
        return _response.data

    async def set_project_for_pictures(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SetProjectForPicturesResponse:
        """
        Assigns, removes, or clears project association for a batch of pictures.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetProjectForPicturesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.set_project_for_pictures(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_project_for_pictures(request=request, request_options=request_options)
        return _response.data

    async def apply_scores_for_pictures(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ApplyScoresResponse:
        """
        Applies 0-5 manual scores to multiple pictures in one request while optionally enforcing only-unscored updates.

        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyScoresResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.apply_scores_for_pictures(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_scores_for_pictures(request=request, request_options=request_options)
        return _response.data

    async def get_picture(
        self, id: str, ext: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams the original media file for a picture id when the requested extension matches the stored format.

        Parameters
        ----------
        id : str

        ext : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.get_picture(
                id="id",
                ext="ext",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_picture(id, ext, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_picture_metadata(
        self,
        id: str,
        *,
        smart_score: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureFullMetadataResponse:
        """
        Returns metadata, tags, and optional smart score for a single picture, including embedded file metadata when available.

        Parameters
        ----------
        id : str

        smart_score : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureFullMetadataResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.get_picture_metadata(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_picture_metadata(
            id, smart_score=smart_score, request_options=request_options
        )
        return _response.data

    async def delete_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureDeleteResponse:
        """
        Soft-deletes a picture by marking it deleted, making it appear in scrapheap views.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.delete_picture(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_picture(id, request_options=request_options)
        return _response.data

    async def patch_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PicturePatchResponse:
        """
        Updates mutable picture fields from query/body parameters, including tag replacement when provided.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PicturePatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.patch_picture(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_picture(id, request_options=request_options)
        return _response.data

    async def restore_scrapheap(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapheapRestoreResponse:
        """
        Restores deleted pictures from scrapheap, either all deleted pictures or a provided picture id subset.

        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapheapRestoreResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.restore_scrapheap(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_scrapheap(request=request, request_options=request_options)
        return _response.data

    async def delete_scrapheap_selection(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScrapheapDeleteResponse:
        """
        Permanently removes deleted pictures from database and disk for provided ids or for all scrapheap items when omitted.

        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScrapheapDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.delete_scrapheap_selection(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_scrapheap_selection(request=request, request_options=request_options)
        return _response.data

    async def stream_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        offset: typing.Optional[int] = None,
        batch_limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        grid_lite: typing.Optional[bool] = None,
        stack_leaders_only: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamPicturesResponse:
        """
        Fetches a single batch of pictures and reports completion via an explicit `done` flag derived from the underlying SQL row count (not the post-filter row count). Callers paginate by passing the returned `next_offset` until `done` is true.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism (see /pictures). Omit for natural order.

        descending : typing.Optional[bool]
            Sort direction; true = newest/highest first.

        offset : typing.Optional[int]
            Row offset for this batch (use next_offset).

        batch_limit : typing.Optional[int]
            Rows per batch (1-5000).

        fields : typing.Optional[str]
            Field projection: 'grid', a comma list, or omit.

        grid_lite : typing.Optional[bool]
            When `fields=grid`, omit high-cardinality string fields such as `file_path` to reduce payload size for streaming.

        stack_leaders_only : typing.Optional[bool]
            Collapse stacks to their leader only.

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamPicturesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.stream_pictures(
                sort="DATE",
                batch_limit=1000,
                fields="grid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_pictures(
            sort=sort,
            descending=descending,
            offset=offset,
            batch_limit=batch_limit,
            fields=fields,
            grid_lite=grid_lite,
            stack_leaders_only=stack_leaders_only,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_pictures(
        self,
        *,
        sort: typing.Optional[str] = None,
        descending: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        stack_leaders_only: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        only_deleted: typing.Optional[bool] = None,
        character_id: typing.Optional[str] = None,
        character_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        character_mode: typing.Optional[str] = None,
        set_id: typing.Optional[str] = None,
        set_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        set_mode: typing.Optional[str] = None,
        base_set_id: typing.Optional[str] = None,
        reference_character_id: typing.Optional[str] = None,
        min_score: typing.Optional[int] = None,
        max_score: typing.Optional[int] = None,
        smart_score_bucket: typing.Optional[str] = None,
        resolution_bucket: typing.Optional[str] = None,
        file_path_prefix: typing.Optional[str] = None,
        face_filter: typing.Optional[str] = None,
        shared_only: typing.Optional[bool] = None,
        apply_tag_filter: typing.Optional[bool] = None,
        format: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rejected_tag: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_above: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_confidence_below: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_model: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        comfyui_lora: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reference_folder_id: typing.Optional[str] = None,
        import_source_folder: typing.Optional[str] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PictureCountResponse:
        """
        Returns the total number of pictures matching the same filter set used by `/pictures` and `/pictures/stream`.

        Parameters
        ----------
        sort : typing.Optional[str]
            Sort mechanism; only affects whether a count is computable (CHARACTER_LIKENESS returns null).

        descending : typing.Optional[bool]
            Unused for counting; accepted for parity with /pictures.

        fields : typing.Optional[str]
            Unused for counting; accepted for parity.

        stack_leaders_only : typing.Optional[bool]
            Count stacks as one (their leader).

        project_id : typing.Optional[str]
            Filter by project id or 'UNASSIGNED'

        only_deleted : typing.Optional[bool]
            Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.

        character_id : typing.Optional[str]
            Character filter: a character id, or 'UNASSIGNED'.

        character_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-character filter (repeatable).

        character_mode : typing.Optional[str]
            union | intersection | difference | xor

        set_id : typing.Optional[str]
            Single picture-set filter.

        set_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multi-set filter (repeatable).

        set_mode : typing.Optional[str]
            union | intersection | difference

        base_set_id : typing.Optional[str]
            Base set for set_mode=difference.

        reference_character_id : typing.Optional[str]
            Required reference for sort=CHARACTER_LIKENESS.

        min_score : typing.Optional[int]
            Minimum star score.

        max_score : typing.Optional[int]
            Maximum star score.

        smart_score_bucket : typing.Optional[str]
            unscored | 1-2 | 2-3 | 3-4 | 4-5

        resolution_bucket : typing.Optional[str]
            unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus

        file_path_prefix : typing.Optional[str]
            Restrict to file paths starting with this prefix.

        face_filter : typing.Optional[str]
            with_face | without_face

        shared_only : typing.Optional[bool]
            Only pictures shared with the current user.

        apply_tag_filter : typing.Optional[bool]
            Apply the user's hidden-tag filter.

        format : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by file format (repeatable).

        tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Require these tags (repeatable).

        rejected_tag : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Exclude these tags (repeatable).

        tag_confidence_above : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        tag_confidence_below : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            'tag:threshold' prediction filter (repeatable).

        comfyui_model : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI model (repeatable).

        comfyui_lora : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by ComfyUI LoRA (repeatable).

        reference_folder_id : typing.Optional[str]
            Filter by reference-folder id.

        import_source_folder : typing.Optional[str]
            Filter by import source folder.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Restrict to specific picture ids (repeatable).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureCountResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pictures.count_pictures(
                sort="DATE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_pictures(
            sort=sort,
            descending=descending,
            fields=fields,
            stack_leaders_only=stack_leaders_only,
            project_id=project_id,
            only_deleted=only_deleted,
            character_id=character_id,
            character_ids=character_ids,
            character_mode=character_mode,
            set_id=set_id,
            set_ids=set_ids,
            set_mode=set_mode,
            base_set_id=base_set_id,
            reference_character_id=reference_character_id,
            min_score=min_score,
            max_score=max_score,
            smart_score_bucket=smart_score_bucket,
            resolution_bucket=resolution_bucket,
            file_path_prefix=file_path_prefix,
            face_filter=face_filter,
            shared_only=shared_only,
            apply_tag_filter=apply_tag_filter,
            format=format,
            tag=tag,
            rejected_tag=rejected_tag,
            tag_confidence_above=tag_confidence_above,
            tag_confidence_below=tag_confidence_below,
            comfyui_model=comfyui_model,
            comfyui_lora=comfyui_lora,
            reference_folder_id=reference_folder_id,
            import_source_folder=import_source_folder,
            id=id,
            request_options=request_options,
        )
        return _response.data
