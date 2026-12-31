

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.app import App
from ..types.backup_bundle import BackupBundle
from ..types.error import Error
from .types.backup_snapshots_config_cadence import BackupSnapshotsConfigCadence
from .types.get_api_backup_snapshots_response import GetApiBackupSnapshotsResponse
from .types.post_api_backup_preview_response import PostApiBackupPreviewResponse
from .types.post_api_backup_restore_request_allow_untrusted import PostApiBackupRestoreRequestAllowUntrusted
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBackupClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def export_a_versioned_backup_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BackupBundle]:
        """
        Returns a JSON bundle with every app, label, snapshot, annotation,
        notification, focus state, and feature-flag override. Signed with this
        install's key, so it restores here without extra flags.

        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/backup/` is one of the
        proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackupBundle]
            JSON bundle.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackupBundle,
                    parse_obj_as(
                        type_=BackupBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def preview_a_bundle_before_restore(
        self,
        *,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiBackupPreviewResponse]:
        """
        Read-only — returns a summary of what would be replaced if this bundle
        were restored. Use before calling `POST /api/backup/restore`.

        Parameters
        ----------
        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiBackupPreviewResponse]
            Preview of the restore impact.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/preview",
            method="POST",
            json={
                "version": version,
                "exportedAt": exported_at,
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=typing.Sequence[App], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostApiBackupPreviewResponse,
                    parse_obj_as(
                        type_=PostApiBackupPreviewResponse,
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

    def restore_a_backup_bundle(
        self,
        *,
        allow_untrusted: typing.Optional[PostApiBackupRestoreRequestAllowUntrusted] = None,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Wipes the existing database and reloads from the bundle. There is no
        `confirm` parameter — the typed `RESTORE` step exists only in the
        browser UI, so an API call restores immediately.

        Envelopes are HMAC-signed with a key unique to the exporting install.
        A bundle from anywhere else fails verification and is rejected with
        409 unless `allowUntrusted` is set.

        Rate-limited to 3 attempts per 10 minutes.

        Parameters
        ----------
        allow_untrusted : typing.Optional[PostApiBackupRestoreRequestAllowUntrusted]
            Restore a bundle whose signature doesn't match this install.
            Equivalent to the `x-allow-untrusted-backup` header.

        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/restore",
            method="POST",
            params={
                "allowUntrusted": allow_untrusted,
            },
            json={
                "version": version,
                "exportedAt": exported_at,
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=typing.Sequence[App], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def list_server_local_rolling_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiBackupSnapshotsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiBackupSnapshotsResponse]
            Snapshot files in `data/backups/` under the data directory.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiBackupSnapshotsResponse,
                    parse_obj_as(
                        type_=GetApiBackupSnapshotsResponse,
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

    def create_a_server_local_snapshot_now(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_snapshot_schedule_retention(
        self,
        *,
        cadence: typing.Optional[BackupSnapshotsConfigCadence] = OMIT,
        retention: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        cadence : typing.Optional[BackupSnapshotsConfigCadence]

        retention : typing.Optional[int]
            How many recent snapshots to keep.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="PUT",
            json={
                "cadence": cadence,
                "retention": retention,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def download_one_server_local_snapshot_file(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BackupBundle]:
        """
        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BackupBundle]
            JSON bundle.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/backup/snapshots/{encode_path_param(filename)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackupBundle,
                    parse_obj_as(
                        type_=BackupBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawBackupClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def export_a_versioned_backup_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BackupBundle]:
        """
        Returns a JSON bundle with every app, label, snapshot, annotation,
        notification, focus state, and feature-flag override. Signed with this
        install's key, so it restores here without extra flags.

        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/backup/` is one of the
        proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackupBundle]
            JSON bundle.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackupBundle,
                    parse_obj_as(
                        type_=BackupBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def preview_a_bundle_before_restore(
        self,
        *,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiBackupPreviewResponse]:
        """
        Read-only — returns a summary of what would be replaced if this bundle
        were restored. Use before calling `POST /api/backup/restore`.

        Parameters
        ----------
        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiBackupPreviewResponse]
            Preview of the restore impact.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/preview",
            method="POST",
            json={
                "version": version,
                "exportedAt": exported_at,
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=typing.Sequence[App], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostApiBackupPreviewResponse,
                    parse_obj_as(
                        type_=PostApiBackupPreviewResponse,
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

    async def restore_a_backup_bundle(
        self,
        *,
        allow_untrusted: typing.Optional[PostApiBackupRestoreRequestAllowUntrusted] = None,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Wipes the existing database and reloads from the bundle. There is no
        `confirm` parameter — the typed `RESTORE` step exists only in the
        browser UI, so an API call restores immediately.

        Envelopes are HMAC-signed with a key unique to the exporting install.
        A bundle from anywhere else fails verification and is rejected with
        409 unless `allowUntrusted` is set.

        Rate-limited to 3 attempts per 10 minutes.

        Parameters
        ----------
        allow_untrusted : typing.Optional[PostApiBackupRestoreRequestAllowUntrusted]
            Restore a bundle whose signature doesn't match this install.
            Equivalent to the `x-allow-untrusted-backup` header.

        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/restore",
            method="POST",
            params={
                "allowUntrusted": allow_untrusted,
            },
            json={
                "version": version,
                "exportedAt": exported_at,
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=typing.Sequence[App], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def list_server_local_rolling_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiBackupSnapshotsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiBackupSnapshotsResponse]
            Snapshot files in `data/backups/` under the data directory.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiBackupSnapshotsResponse,
                    parse_obj_as(
                        type_=GetApiBackupSnapshotsResponse,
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

    async def create_a_server_local_snapshot_now(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_snapshot_schedule_retention(
        self,
        *,
        cadence: typing.Optional[BackupSnapshotsConfigCadence] = OMIT,
        retention: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        cadence : typing.Optional[BackupSnapshotsConfigCadence]

        retention : typing.Optional[int]
            How many recent snapshots to keep.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/backup/snapshots",
            method="PUT",
            json={
                "cadence": cadence,
                "retention": retention,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def download_one_server_local_snapshot_file(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BackupBundle]:
        """
        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BackupBundle]
            JSON bundle.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/backup/snapshots/{encode_path_param(filename)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BackupBundle,
                    parse_obj_as(
                        type_=BackupBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
