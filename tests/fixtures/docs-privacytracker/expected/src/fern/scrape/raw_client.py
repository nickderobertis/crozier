

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.error import Error
from ..types.scrape_result import ScrapeResult
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawScrapeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def scrape_app_store_privacy_labels(
        self,
        *,
        urls: typing.Sequence[str],
        resync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ScrapeResult]:
        """
        Fetches each App Store URL, parses the privacy section, and persists
        the result. With `resync: true`, re-scrapes apps already in the DB and
        produces change notifications.

        Parameters
        ----------
        urls : typing.Sequence[str]

        resync : typing.Optional[bool]
            Re-scrape an app already in the database (produces change notifications).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScrapeResult]
            Scrape complete.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/scrape",
            method="POST",
            json={
                "urls": urls,
                "resync": resync,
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
                    ScrapeResult,
                    parse_obj_as(
                        type_=ScrapeResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawScrapeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def scrape_app_store_privacy_labels(
        self,
        *,
        urls: typing.Sequence[str],
        resync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ScrapeResult]:
        """
        Fetches each App Store URL, parses the privacy section, and persists
        the result. With `resync: true`, re-scrapes apps already in the DB and
        produces change notifications.

        Parameters
        ----------
        urls : typing.Sequence[str]

        resync : typing.Optional[bool]
            Re-scrape an app already in the database (produces change notifications).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScrapeResult]
            Scrape complete.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/scrape",
            method="POST",
            json={
                "urls": urls,
                "resync": resync,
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
                    ScrapeResult,
                    parse_obj_as(
                        type_=ScrapeResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
