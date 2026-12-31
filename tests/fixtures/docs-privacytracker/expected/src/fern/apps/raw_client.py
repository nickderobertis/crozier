

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from .types.get_api_apps_id_history_stats_response import GetApiAppsIdHistoryStatsResponse
from .types.get_api_apps_request_meta import GetApiAppsRequestMeta
from .types.get_api_apps_request_view import GetApiAppsRequestView
from .types.get_api_apps_response import GetApiAppsResponse
from .types.post_api_apps_id_import_history_response import PostApiAppsIdImportHistoryResponse
from pydantic import ValidationError


class RawAppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_tracked_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[GetApiAppsRequestMeta] = None,
        view: typing.Optional[GetApiAppsRequestView] = None,
        devices: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiAppsResponse]:
        """
        Without `limit`, returns the complete fleet as a bare JSON array —
        the legacy form, kept stable for existing consumers. Its response
        size grows linearly with the fleet (~0.7 KB per app), so for
        installs tracking more than ~1,000 apps prefer the paginated form:
        the presence of `limit` switches the response to an
        `{ apps, total, limit, offset }` envelope. Pages are ordered by app
        name (then id), so `offset` paging is deterministic across requests.

        Pass `devices` to restrict any list form to apps on particular
        devices. Without it the response always covers the whole library,
        whatever device is picked in the app's device menu.

        Parameters
        ----------
        limit : typing.Optional[int]
            Page size (1–500). Supplying this parameter opts into the
            paginated envelope response; values outside the range return 400.

        offset : typing.Optional[int]
            Row offset into the name-ordered fleet. Only meaningful together
            with `limit`. An offset past the end returns an empty page, not
            an error.

        meta : typing.Optional[GetApiAppsRequestMeta]
            With `meta=grid` (and `limit`), the envelope gains a `meta`
            object carrying the per-app side-band maps the apps grid
            renders — profile badges, user verdicts, pending-change
            breakdown, and device links — scoped to the returned page.

        view : typing.Optional[GetApiAppsRequestView]
            Returns the grouped privacy view used by dashboards.

        devices : typing.Optional[str]
            Restricts every list form — the bare array, the paginated
            envelope, and `view=grouped` — to apps on the given devices: a
            comma-separated list of device IDs, optionally including
            `unattached` for apps linked to no device, or `all`. In the
            envelope, `total` counts the restricted set and pages are drawn
            from it, so `offset` paging stays consistent. Opt-in: omitting it
            always returns the whole library. IDs that don't match a device
            are ignored; if nothing matches, the whole library is returned.
            See [Devices](/devices).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiAppsResponse]
            Bare array of apps (no `limit`), or a pagination envelope
            (with `limit`).
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/apps",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "meta": meta,
                "view": view,
                "devices": devices,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAppsResponse,
                    parse_obj_as(
                        type_=GetApiAppsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_an_app(self, *, id: int, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Removes the app and its snapshots. Destructive — requires same-origin
        and (if configured) the admin token.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/apps",
            method="DELETE",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def mark_an_apps_changes_acknowledged(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Resets `apps.changeCount` to 0 for this app.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/acknowledge",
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

    def import_wayback_history_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostApiAppsIdImportHistoryResponse]:
        """
        Walks each calendar quarter from Q1 2021 (1 February 2021) forward and pulls the closest archive.org capture.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiAppsIdImportHistoryResponse]
            Import complete.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/import-history",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostApiAppsIdImportHistoryResponse,
                    parse_obj_as(
                        type_=PostApiAppsIdImportHistoryResponse,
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

    def purge_wayback_rows_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/import-history",
            method="DELETE",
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

    def per_app_history_aggregates(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiAppsIdHistoryStatsResponse]:
        """
        Returns timeline aggregate widgets — `categoryTrend` (added/removed
        per quarter) and `quarterly` (change-event counts for the sparkline).
        Calendar quarters are aligned to Q1 2021 (1 February 2021), the earliest era Apple's HTML carries privacy nutrition labels.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiAppsIdHistoryStatsResponse]
            Aggregates for the app's timeline.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/history-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAppsIdHistoryStatsResponse,
                    parse_obj_as(
                        type_=GetApiAppsIdHistoryStatsResponse,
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


class AsyncRawAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_tracked_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[GetApiAppsRequestMeta] = None,
        view: typing.Optional[GetApiAppsRequestView] = None,
        devices: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiAppsResponse]:
        """
        Without `limit`, returns the complete fleet as a bare JSON array —
        the legacy form, kept stable for existing consumers. Its response
        size grows linearly with the fleet (~0.7 KB per app), so for
        installs tracking more than ~1,000 apps prefer the paginated form:
        the presence of `limit` switches the response to an
        `{ apps, total, limit, offset }` envelope. Pages are ordered by app
        name (then id), so `offset` paging is deterministic across requests.

        Pass `devices` to restrict any list form to apps on particular
        devices. Without it the response always covers the whole library,
        whatever device is picked in the app's device menu.

        Parameters
        ----------
        limit : typing.Optional[int]
            Page size (1–500). Supplying this parameter opts into the
            paginated envelope response; values outside the range return 400.

        offset : typing.Optional[int]
            Row offset into the name-ordered fleet. Only meaningful together
            with `limit`. An offset past the end returns an empty page, not
            an error.

        meta : typing.Optional[GetApiAppsRequestMeta]
            With `meta=grid` (and `limit`), the envelope gains a `meta`
            object carrying the per-app side-band maps the apps grid
            renders — profile badges, user verdicts, pending-change
            breakdown, and device links — scoped to the returned page.

        view : typing.Optional[GetApiAppsRequestView]
            Returns the grouped privacy view used by dashboards.

        devices : typing.Optional[str]
            Restricts every list form — the bare array, the paginated
            envelope, and `view=grouped` — to apps on the given devices: a
            comma-separated list of device IDs, optionally including
            `unattached` for apps linked to no device, or `all`. In the
            envelope, `total` counts the restricted set and pages are drawn
            from it, so `offset` paging stays consistent. Opt-in: omitting it
            always returns the whole library. IDs that don't match a device
            are ignored; if nothing matches, the whole library is returned.
            See [Devices](/devices).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiAppsResponse]
            Bare array of apps (no `limit`), or a pagination envelope
            (with `limit`).
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/apps",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "meta": meta,
                "view": view,
                "devices": devices,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAppsResponse,
                    parse_obj_as(
                        type_=GetApiAppsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_an_app(
        self, *, id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Removes the app and its snapshots. Destructive — requires same-origin
        and (if configured) the admin token.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/apps",
            method="DELETE",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def mark_an_apps_changes_acknowledged(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Resets `apps.changeCount` to 0 for this app.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/acknowledge",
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

    async def import_wayback_history_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostApiAppsIdImportHistoryResponse]:
        """
        Walks each calendar quarter from Q1 2021 (1 February 2021) forward and pulls the closest archive.org capture.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiAppsIdImportHistoryResponse]
            Import complete.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/import-history",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostApiAppsIdImportHistoryResponse,
                    parse_obj_as(
                        type_=PostApiAppsIdImportHistoryResponse,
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

    async def purge_wayback_rows_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/import-history",
            method="DELETE",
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

    async def per_app_history_aggregates(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiAppsIdHistoryStatsResponse]:
        """
        Returns timeline aggregate widgets — `categoryTrend` (added/removed
        per quarter) and `quarterly` (change-event counts for the sparkline).
        Calendar quarters are aligned to Q1 2021 (1 February 2021), the earliest era Apple's HTML carries privacy nutrition labels.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiAppsIdHistoryStatsResponse]
            Aggregates for the app's timeline.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/apps/{encode_path_param(id)}/history-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAppsIdHistoryStatsResponse,
                    parse_obj_as(
                        type_=GetApiAppsIdHistoryStatsResponse,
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
