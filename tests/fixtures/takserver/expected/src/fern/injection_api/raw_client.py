

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.api_response_collection_injector_config import ApiResponseCollectionInjectorConfig
from ..types.api_response_set_injector_config import ApiResponseSetInjectorConfig
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInjectionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_cot_injectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    def put_cot_injector(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        to_inject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        to_inject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="POST",
            json={
                "uid": uid,
                "toInject": to_inject,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    def delete_injector(
        self, *, uid: str, to_inject: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        uid : str

        to_inject : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="DELETE",
            params={
                "uid": uid,
                "toInject": to_inject,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    def get_one_cot_injector(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseCollectionInjectorConfig]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseCollectionInjectorConfig]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/injectors/cot/uid/{encode_path_param(uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseCollectionInjectorConfig,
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


class AsyncRawInjectionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_cot_injectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    async def put_cot_injector(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        to_inject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        to_inject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="POST",
            json={
                "uid": uid,
                "toInject": to_inject,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    async def delete_injector(
        self, *, uid: str, to_inject: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetInjectorConfig]:
        """
        Parameters
        ----------
        uid : str

        to_inject : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetInjectorConfig]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/injectors/cot/uid",
            method="DELETE",
            params={
                "uid": uid,
                "toInject": to_inject,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseSetInjectorConfig,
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

    async def get_one_cot_injector(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseCollectionInjectorConfig]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseCollectionInjectorConfig]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/injectors/cot/uid/{encode_path_param(uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionInjectorConfig,
                    parse_obj_as(
                        type_=ApiResponseCollectionInjectorConfig,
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
