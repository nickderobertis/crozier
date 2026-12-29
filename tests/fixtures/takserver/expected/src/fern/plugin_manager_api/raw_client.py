

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_collection_plugin_info import ApiResponseCollectionPluginInfo
from pydantic import ValidationError


class RawPluginManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def change_plugin_started_status(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/started",
            method="POST",
            params={
                "name": name,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def change_plugin_enabled_setting(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/enabled",
            method="POST",
            params={
                "name": name,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def change_plugin_archive_setting(
        self, *, name: str, archive_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        archive_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/archive",
            method="POST",
            params={
                "name": name,
                "archiveEnabled": archive_enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def change_all_plugin_started_status(
        self, *, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/all/started",
            method="POST",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def get_all_plugin_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseCollectionPluginInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseCollectionPluginInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionPluginInfo,
                    parse_obj_as(
                        type_=ApiResponseCollectionPluginInfo,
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


class AsyncRawPluginManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def change_plugin_started_status(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/started",
            method="POST",
            params={
                "name": name,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def change_plugin_enabled_setting(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/enabled",
            method="POST",
            params={
                "name": name,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def change_plugin_archive_setting(
        self, *, name: str, archive_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        archive_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/archive",
            method="POST",
            params={
                "name": name,
                "archiveEnabled": archive_enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def change_all_plugin_started_status(
        self, *, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/all/started",
            method="POST",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def get_all_plugin_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseCollectionPluginInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseCollectionPluginInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/plugins/info/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionPluginInfo,
                    parse_obj_as(
                        type_=ApiResponseCollectionPluginInfo,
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
