

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_compare_response import GetApiCompareResponse
from .types.get_api_related_apps_response import GetApiRelatedAppsResponse
from pydantic import ValidationError


class RawCompareClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def compare_data_across_tracked_apps(
        self,
        *,
        app_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiCompareResponse]:
        """
        Parameters
        ----------
        app_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Comma-separated app ids to compare.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiCompareResponse]
            Side-by-side comparison payload.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare",
            method="GET",
            params={
                "appIds": ",".join(map(str, app_ids)) if isinstance(app_ids, (list, tuple, set)) else app_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiCompareResponse,
                    parse_obj_as(
                        type_=GetApiCompareResponse,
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

    def related_app_suggestions(
        self, *, app_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiRelatedAppsResponse]:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiRelatedAppsResponse]
            Suggestions based on label overlap and category proximity.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/related-apps",
            method="GET",
            params={
                "appId": app_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiRelatedAppsResponse,
                    parse_obj_as(
                        type_=GetApiRelatedAppsResponse,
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


class AsyncRawCompareClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def compare_data_across_tracked_apps(
        self,
        *,
        app_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiCompareResponse]:
        """
        Parameters
        ----------
        app_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Comma-separated app ids to compare.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiCompareResponse]
            Side-by-side comparison payload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare",
            method="GET",
            params={
                "appIds": ",".join(map(str, app_ids)) if isinstance(app_ids, (list, tuple, set)) else app_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiCompareResponse,
                    parse_obj_as(
                        type_=GetApiCompareResponse,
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

    async def related_app_suggestions(
        self, *, app_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiRelatedAppsResponse]:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiRelatedAppsResponse]
            Suggestions based on label overlap and category proximity.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/related-apps",
            method="GET",
            params={
                "appId": app_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiRelatedAppsResponse,
                    parse_obj_as(
                        type_=GetApiRelatedAppsResponse,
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
