

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_changelog_response import GetApiChangelogResponse
from pydantic import ValidationError


class RawChangelogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_the_universal_changelog_feed(
        self,
        *,
        from_: typing.Optional[int] = None,
        to: typing.Optional[int] = None,
        app_id: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiChangelogResponse]:
        """
        Every recorded change across all tracked apps, one row per change
        entry, newest snapshot first. Only snapshots flagged as having
        changes are read: label, accessibility and age-rating changes from
        syncs, label changes back-filled from the Internet Archive, and
        privacy-policy text changes flagged while
        `flag.notifications.types.policy_updates` was on. Wayback import
        attempts aren't changes, so the `wayback` type and the
        `wayback-attempt` category never match.

        The feed reads the newest `limit` × 8 of those snapshots (4,000 at
        most), filters their entries, then applies `offset` and `limit`. On
        a long history, `total` counts only the entries in those snapshots,
        and paging with `offset` stops there.

        Parameters
        ----------
        from_ : typing.Optional[int]
            Only snapshots taken at or after this time (Unix ms).

        to : typing.Optional[int]
            Only snapshots taken at or before this time (Unix ms).

        app_id : typing.Optional[str]
            Only this app's changes (Apple's numeric track ID). Ignored unless
            it contains only letters, digits, `_` and `-`.

        type : typing.Optional[str]
            Comma-separated entry types to include: `added`, `removed`,
            `modified`, `policy`, `wayback`. Other values are dropped, and if
            none are left, every type is returned.

        category : typing.Optional[str]
            Comma-separated entry categories to include: `privacy-label`,
            `privacy-policy`, `wayback-attempt`, `accessibility`. An entry
            with no `category` counts as `privacy-label`. Other values,
            `age-rating` included, are dropped, and if none are left, every
            category is returned.

        limit : typing.Optional[int]
            Page size. Larger values are treated as 500.

        offset : typing.Optional[int]
            Entries to skip from the start of the filtered list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiChangelogResponse]
            One row per change entry, newest first.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/changelog",
            method="GET",
            params={
                "from": from_,
                "to": to,
                "appId": app_id,
                "type": type,
                "category": category,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiChangelogResponse,
                    parse_obj_as(
                        type_=GetApiChangelogResponse,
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


class AsyncRawChangelogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_the_universal_changelog_feed(
        self,
        *,
        from_: typing.Optional[int] = None,
        to: typing.Optional[int] = None,
        app_id: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiChangelogResponse]:
        """
        Every recorded change across all tracked apps, one row per change
        entry, newest snapshot first. Only snapshots flagged as having
        changes are read: label, accessibility and age-rating changes from
        syncs, label changes back-filled from the Internet Archive, and
        privacy-policy text changes flagged while
        `flag.notifications.types.policy_updates` was on. Wayback import
        attempts aren't changes, so the `wayback` type and the
        `wayback-attempt` category never match.

        The feed reads the newest `limit` × 8 of those snapshots (4,000 at
        most), filters their entries, then applies `offset` and `limit`. On
        a long history, `total` counts only the entries in those snapshots,
        and paging with `offset` stops there.

        Parameters
        ----------
        from_ : typing.Optional[int]
            Only snapshots taken at or after this time (Unix ms).

        to : typing.Optional[int]
            Only snapshots taken at or before this time (Unix ms).

        app_id : typing.Optional[str]
            Only this app's changes (Apple's numeric track ID). Ignored unless
            it contains only letters, digits, `_` and `-`.

        type : typing.Optional[str]
            Comma-separated entry types to include: `added`, `removed`,
            `modified`, `policy`, `wayback`. Other values are dropped, and if
            none are left, every type is returned.

        category : typing.Optional[str]
            Comma-separated entry categories to include: `privacy-label`,
            `privacy-policy`, `wayback-attempt`, `accessibility`. An entry
            with no `category` counts as `privacy-label`. Other values,
            `age-rating` included, are dropped, and if none are left, every
            category is returned.

        limit : typing.Optional[int]
            Page size. Larger values are treated as 500.

        offset : typing.Optional[int]
            Entries to skip from the start of the filtered list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiChangelogResponse]
            One row per change entry, newest first.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/changelog",
            method="GET",
            params={
                "from": from_,
                "to": to,
                "appId": app_id,
                "type": type,
                "category": category,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiChangelogResponse,
                    parse_obj_as(
                        type_=GetApiChangelogResponse,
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
