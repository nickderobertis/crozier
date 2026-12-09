

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.datetime_utils import serialize_datetime
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.parse_error import ParsingError
from .core.request_options import RequestOptions
from .types.instant import Instant
from pydantic import ValidationError


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_visits(
        self,
        *,
        until: dt.datetime,
        at: dt.datetime,
        since: typing.Optional[dt.datetime] = None,
        seen: typing.Optional[dt.datetime] = None,
        last_seen_by_any_registered_visitor: typing.Optional[Instant] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        until : dt.datetime

        at : dt.datetime

        since : typing.Optional[dt.datetime]

        seen : typing.Optional[dt.datetime]

        last_seen_by_any_registered_visitor : typing.Optional[Instant]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "visits",
            method="GET",
            params={
                "until": serialize_datetime(until),
                "since": serialize_datetime(since) if since is not None else None,
                "at": serialize_datetime(at),
                "seen": serialize_datetime(seen) if seen is not None else None,
                "lastSeenByAnyRegisteredVisitor": serialize_datetime(last_seen_by_any_registered_visitor)
                if last_seen_by_any_registered_visitor is not None
                else None,
            },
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_visits(
        self,
        *,
        until: dt.datetime,
        at: dt.datetime,
        since: typing.Optional[dt.datetime] = None,
        seen: typing.Optional[dt.datetime] = None,
        last_seen_by_any_registered_visitor: typing.Optional[Instant] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        until : dt.datetime

        at : dt.datetime

        since : typing.Optional[dt.datetime]

        seen : typing.Optional[dt.datetime]

        last_seen_by_any_registered_visitor : typing.Optional[Instant]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "visits",
            method="GET",
            params={
                "until": serialize_datetime(until),
                "since": serialize_datetime(since) if since is not None else None,
                "at": serialize_datetime(at),
                "seen": serialize_datetime(seen) if seen is not None else None,
                "lastSeenByAnyRegisteredVisitor": serialize_datetime(last_seen_by_any_registered_visitor)
                if last_seen_by_any_registered_visitor is not None
                else None,
            },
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
