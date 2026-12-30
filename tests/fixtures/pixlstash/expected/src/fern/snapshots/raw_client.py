

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.hash_compare_response import HashCompareResponse
from ..types.http_validation_error import HttpValidationError
from ..types.restore_preview_response import RestorePreviewResponse
from ..types.restore_report_response import RestoreReportResponse
from ..types.snapshot_response import SnapshotResponse
from ..types.snapshots_status_response import SnapshotsStatusResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSnapshotsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SnapshotResponse]]:
        """
        Return all snapshots ordered by creation date (newest first).

        Each row is enriched with manifest resource counts and an
        ``is_compatible`` flag (``false`` when the snapshot schema version is
        newer than the live DB — restore would require a downgrade, which is
        unsupported).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SnapshotResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/snapshots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SnapshotResponse],
                    parse_obj_as(
                        type_=typing.List[SnapshotResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_snapshot(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SnapshotResponse]:
        """
        Create a manual snapshot snapshot.

        Authentication is required.  Returns the new snapshot record.

        Parameters
        ----------
        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SnapshotResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/snapshots",
            method="POST",
            json={
                "label": label,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotResponse,
                    parse_obj_as(
                        type_=SnapshotResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def snapshots_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SnapshotsStatusResponse]:
        """
        Return the currently-running restore or snapshot job, if any.

        ``active_job`` is ``null`` when no job is in progress.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SnapshotsStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/snapshots/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotsStatusResponse,
                    parse_obj_as(
                        type_=SnapshotsStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_snapshot(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a snapshot and its snapshot files.

        Any snapshot may be deleted, including the most recent DAILY / WEEKLY /
        MONTHLY one — the GFS scheduler will simply create a fresh snapshot for
        the current period on its next pass.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rename_snapshot(
        self,
        snapshot_id: int,
        *,
        label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SnapshotResponse]:
        """
        Update the label of a snapshot.

        Authentication is required.  Works for all snapshot kinds.

        Parameters
        ----------
        snapshot_id : int

        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SnapshotResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}",
            method="PATCH",
            json={
                "label": label,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotResponse,
                    parse_obj_as(
                        type_=SnapshotResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_full_restore(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview of a full restore.

        No data is written.  The response includes a summary of what would
        change and per-resource diff entries (capped at 200).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_resource_restore(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview of a single-resource restore.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/{encode_path_param(resource_type)}/{encode_path_param(resource_id)}/preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_batch_restore(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview for a batch of resources.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/preview/batch",
            method="POST",
            json={
                "resources": resources,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_snapshot(
        self,
        snapshot_id: int,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        allow_without_safety: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestoreReportResponse]:
        """
        Replace the live database with the given snapshot snapshot.

        Authentication is required.  Returns a summary of the restore.

        Body params:
            - ``dry_run``: skip the actual swap; return what the restore
              would do.
            - ``allow_without_safety``: proceed even if the pre-restore
              safety snapshot fails. The safety snapshot is the only
              rollback path; the default (False) refuses the restore with
              412 rather than silently leave the user with no recovery
              point.

        Parameters
        ----------
        snapshot_id : int

        dry_run : typing.Optional[bool]

        allow_without_safety : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore",
            method="POST",
            json={
                "dry_run": dry_run,
                "allow_without_safety": allow_without_safety,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_batch(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestoreReportResponse]:
        """
        Restore a batch of resources from a snapshot in one operation.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …],
                  "confirm_restore_dependencies": false}``

        If any item references parents (Character / PictureSet / Project)
        that have since been deleted from live, the response is HTTP 409
        with body ``{"code": "missing_dependencies", "missing": {...}}``
        and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.  Returns a combined RestoreReport.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/batch",
            method="POST",
            json={
                "resources": resources,
                "confirm_restore_dependencies": confirm_restore_dependencies,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def hash_compare(
        self,
        snapshot_id: int,
        *,
        picture_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HashCompareResponse]:
        """
        Compare live metadata_hash values against a snapshot snapshot.

        For each requested picture ID, compares the ``metadata_hash`` stored
        in the live DB against the value in the snapshot.  A NULL hash on
        either side means "potentially changed" (conservative).

        Body: ``{"picture_ids": [42, 43, …]}``

        Returns:
            ``{"identical_ids": [...], "changed_ids": [...]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        picture_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HashCompareResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/hash-compare",
            method="POST",
            json={
                "picture_ids": picture_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HashCompareResponse,
                    parse_obj_as(
                        type_=HashCompareResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_resource(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RestoreReportResponse]:
        """
        Restore a single resource from a snapshot snapshot.

        ``resource_type`` must be one of ``picture``, ``picture_set``,
        ``project``, or ``character``.

        If the snapshot rows reference parents (Character / PictureSet /
        Project) that have since been deleted from live, the response
        is HTTP 409 with body ``{"code": "missing_dependencies",
        "missing": {...}}`` and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/{encode_path_param(resource_type)}/{encode_path_param(resource_id)}",
            method="POST",
            json={
                "confirm_restore_dependencies": confirm_restore_dependencies,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSnapshotsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SnapshotResponse]]:
        """
        Return all snapshots ordered by creation date (newest first).

        Each row is enriched with manifest resource counts and an
        ``is_compatible`` flag (``false`` when the snapshot schema version is
        newer than the live DB — restore would require a downgrade, which is
        unsupported).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SnapshotResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/snapshots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SnapshotResponse],
                    parse_obj_as(
                        type_=typing.List[SnapshotResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_snapshot(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SnapshotResponse]:
        """
        Create a manual snapshot snapshot.

        Authentication is required.  Returns the new snapshot record.

        Parameters
        ----------
        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SnapshotResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/snapshots",
            method="POST",
            json={
                "label": label,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotResponse,
                    parse_obj_as(
                        type_=SnapshotResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def snapshots_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SnapshotsStatusResponse]:
        """
        Return the currently-running restore or snapshot job, if any.

        ``active_job`` is ``null`` when no job is in progress.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SnapshotsStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/snapshots/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotsStatusResponse,
                    parse_obj_as(
                        type_=SnapshotsStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_snapshot(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a snapshot and its snapshot files.

        Any snapshot may be deleted, including the most recent DAILY / WEEKLY /
        MONTHLY one — the GFS scheduler will simply create a fresh snapshot for
        the current period on its next pass.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rename_snapshot(
        self,
        snapshot_id: int,
        *,
        label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SnapshotResponse]:
        """
        Update the label of a snapshot.

        Authentication is required.  Works for all snapshot kinds.

        Parameters
        ----------
        snapshot_id : int

        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SnapshotResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}",
            method="PATCH",
            json={
                "label": label,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SnapshotResponse,
                    parse_obj_as(
                        type_=SnapshotResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_full_restore(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview of a full restore.

        No data is written.  The response includes a summary of what would
        change and per-resource diff entries (capped at 200).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_resource_restore(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview of a single-resource restore.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/{encode_path_param(resource_type)}/{encode_path_param(resource_id)}/preview",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_batch_restore(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestorePreviewResponse]:
        """
        Return a dry-run preview for a batch of resources.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestorePreviewResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/preview/batch",
            method="POST",
            json={
                "resources": resources,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestorePreviewResponse,
                    parse_obj_as(
                        type_=RestorePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_snapshot(
        self,
        snapshot_id: int,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        allow_without_safety: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestoreReportResponse]:
        """
        Replace the live database with the given snapshot snapshot.

        Authentication is required.  Returns a summary of the restore.

        Body params:
            - ``dry_run``: skip the actual swap; return what the restore
              would do.
            - ``allow_without_safety``: proceed even if the pre-restore
              safety snapshot fails. The safety snapshot is the only
              rollback path; the default (False) refuses the restore with
              412 rather than silently leave the user with no recovery
              point.

        Parameters
        ----------
        snapshot_id : int

        dry_run : typing.Optional[bool]

        allow_without_safety : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore",
            method="POST",
            json={
                "dry_run": dry_run,
                "allow_without_safety": allow_without_safety,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_batch(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestoreReportResponse]:
        """
        Restore a batch of resources from a snapshot in one operation.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …],
                  "confirm_restore_dependencies": false}``

        If any item references parents (Character / PictureSet / Project)
        that have since been deleted from live, the response is HTTP 409
        with body ``{"code": "missing_dependencies", "missing": {...}}``
        and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.  Returns a combined RestoreReport.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/batch",
            method="POST",
            json={
                "resources": resources,
                "confirm_restore_dependencies": confirm_restore_dependencies,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def hash_compare(
        self,
        snapshot_id: int,
        *,
        picture_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HashCompareResponse]:
        """
        Compare live metadata_hash values against a snapshot snapshot.

        For each requested picture ID, compares the ``metadata_hash`` stored
        in the live DB against the value in the snapshot.  A NULL hash on
        either side means "potentially changed" (conservative).

        Body: ``{"picture_ids": [42, 43, …]}``

        Returns:
            ``{"identical_ids": [...], "changed_ids": [...]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        picture_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HashCompareResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/hash-compare",
            method="POST",
            json={
                "picture_ids": picture_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HashCompareResponse,
                    parse_obj_as(
                        type_=HashCompareResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_resource(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RestoreReportResponse]:
        """
        Restore a single resource from a snapshot snapshot.

        ``resource_type`` must be one of ``picture``, ``picture_set``,
        ``project``, or ``character``.

        If the snapshot rows reference parents (Character / PictureSet /
        Project) that have since been deleted from live, the response
        is HTTP 409 with body ``{"code": "missing_dependencies",
        "missing": {...}}`` and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestoreReportResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/snapshots/{encode_path_param(snapshot_id)}/restore/{encode_path_param(resource_type)}/{encode_path_param(resource_id)}",
            method="POST",
            json={
                "confirm_restore_dependencies": confirm_restore_dependencies,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestoreReportResponse,
                    parse_obj_as(
                        type_=RestoreReportResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
