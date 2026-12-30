

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.remote_subscription import RemoteSubscription
from .types.get_all_contacts_request_direction import GetAllContactsRequestDirection
from .types.get_all_contacts_request_sort_by import GetAllContactsRequestSortBy
from pydantic import ValidationError


class RawContactsApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_contacts(
        self,
        *,
        sort_by: typing.Optional[GetAllContactsRequestSortBy] = None,
        direction: typing.Optional[GetAllContactsRequestDirection] = None,
        no_federates: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllContactsRequestSortBy]

        direction : typing.Optional[GetAllContactsRequestDirection]

        no_federates : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/contacts/all",
            method="GET",
            params={
                "sortBy": sort_by,
                "direction": direction,
                "noFederates": no_federates,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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


class AsyncRawContactsApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_contacts(
        self,
        *,
        sort_by: typing.Optional[GetAllContactsRequestSortBy] = None,
        direction: typing.Optional[GetAllContactsRequestDirection] = None,
        no_federates: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllContactsRequestSortBy]

        direction : typing.Optional[GetAllContactsRequestDirection]

        no_federates : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/contacts/all",
            method="GET",
            params={
                "sortBy": sort_by,
                "direction": direction,
                "noFederates": no_federates,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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
