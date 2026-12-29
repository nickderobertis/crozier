

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.api_response_list_client_endpoint import ApiResponseListClientEndpoint
from pydantic import ValidationError


class RawContactManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_client_endpoints(
        self,
        *,
        sec_ago: typing.Optional[int] = None,
        show_currently_connected_clients: typing.Optional[str] = None,
        show_most_recent_only: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseListClientEndpoint]:
        """
        Parameters
        ----------
        sec_ago : typing.Optional[int]

        show_currently_connected_clients : typing.Optional[str]

        show_most_recent_only : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListClientEndpoint]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/clientEndPoints",
            method="GET",
            params={
                "secAgo": sec_ago,
                "showCurrentlyConnectedClients": show_currently_connected_clients,
                "showMostRecentOnly": show_most_recent_only,
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListClientEndpoint,
                    parse_obj_as(
                        type_=ApiResponseListClientEndpoint,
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


class AsyncRawContactManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_client_endpoints(
        self,
        *,
        sec_ago: typing.Optional[int] = None,
        show_currently_connected_clients: typing.Optional[str] = None,
        show_most_recent_only: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseListClientEndpoint]:
        """
        Parameters
        ----------
        sec_ago : typing.Optional[int]

        show_currently_connected_clients : typing.Optional[str]

        show_most_recent_only : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListClientEndpoint]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/clientEndPoints",
            method="GET",
            params={
                "secAgo": sec_ago,
                "showCurrentlyConnectedClients": show_currently_connected_clients,
                "showMostRecentOnly": show_most_recent_only,
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListClientEndpoint,
                    parse_obj_as(
                        type_=ApiResponseListClientEndpoint,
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
