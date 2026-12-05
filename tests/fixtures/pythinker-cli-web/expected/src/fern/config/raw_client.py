

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.config_toml import ConfigToml
from ..types.global_config import GlobalConfig
from ..types.http_validation_error import HttpValidationError
from ..types.update_config_toml_response import UpdateConfigTomlResponse
from ..types.update_global_config_response import UpdateGlobalConfigResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_global_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GlobalConfig]:
        """
        Get global (pythinker-code) config snapshot.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GlobalConfig]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/config/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GlobalConfig,
                    parse_obj_as(
                        type_=GlobalConfig,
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

    def update_global_config(
        self,
        *,
        default_model: typing.Optional[str] = OMIT,
        default_thinking: typing.Optional[bool] = OMIT,
        restart_running_sessions: typing.Optional[bool] = OMIT,
        force_restart_busy_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateGlobalConfigResponse]:
        """
        Update global (pythinker-code) default model/thinking.

        Parameters
        ----------
        default_model : typing.Optional[str]
            New default model key

        default_thinking : typing.Optional[bool]
            New default thinking mode

        restart_running_sessions : typing.Optional[bool]
            Whether to restart running sessions

        force_restart_busy_sessions : typing.Optional[bool]
            Whether to force restart busy sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateGlobalConfigResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/config/",
            method="PATCH",
            json={
                "default_model": default_model,
                "default_thinking": default_thinking,
                "restart_running_sessions": restart_running_sessions,
                "force_restart_busy_sessions": force_restart_busy_sessions,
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
                    UpdateGlobalConfigResponse,
                    parse_obj_as(
                        type_=UpdateGlobalConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_config_toml(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[ConfigToml]:
        """
        Get pythinker-code config.toml.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConfigToml]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/config/toml",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigToml,
                    parse_obj_as(
                        type_=ConfigToml,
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

    def update_config_toml(
        self, *, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UpdateConfigTomlResponse]:
        """
        Update pythinker-code config.toml.

        Parameters
        ----------
        content : str
            New TOML content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateConfigTomlResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/config/toml",
            method="PUT",
            json={
                "content": content,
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
                    UpdateConfigTomlResponse,
                    parse_obj_as(
                        type_=UpdateConfigTomlResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_global_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GlobalConfig]:
        """
        Get global (pythinker-code) config snapshot.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GlobalConfig]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/config/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GlobalConfig,
                    parse_obj_as(
                        type_=GlobalConfig,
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

    async def update_global_config(
        self,
        *,
        default_model: typing.Optional[str] = OMIT,
        default_thinking: typing.Optional[bool] = OMIT,
        restart_running_sessions: typing.Optional[bool] = OMIT,
        force_restart_busy_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateGlobalConfigResponse]:
        """
        Update global (pythinker-code) default model/thinking.

        Parameters
        ----------
        default_model : typing.Optional[str]
            New default model key

        default_thinking : typing.Optional[bool]
            New default thinking mode

        restart_running_sessions : typing.Optional[bool]
            Whether to restart running sessions

        force_restart_busy_sessions : typing.Optional[bool]
            Whether to force restart busy sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateGlobalConfigResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/config/",
            method="PATCH",
            json={
                "default_model": default_model,
                "default_thinking": default_thinking,
                "restart_running_sessions": restart_running_sessions,
                "force_restart_busy_sessions": force_restart_busy_sessions,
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
                    UpdateGlobalConfigResponse,
                    parse_obj_as(
                        type_=UpdateGlobalConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_config_toml(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConfigToml]:
        """
        Get pythinker-code config.toml.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConfigToml]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/config/toml",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigToml,
                    parse_obj_as(
                        type_=ConfigToml,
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

    async def update_config_toml(
        self, *, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UpdateConfigTomlResponse]:
        """
        Update pythinker-code config.toml.

        Parameters
        ----------
        content : str
            New TOML content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateConfigTomlResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/config/toml",
            method="PUT",
            json={
                "content": content,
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
                    UpdateConfigTomlResponse,
                    parse_obj_as(
                        type_=UpdateConfigTomlResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
