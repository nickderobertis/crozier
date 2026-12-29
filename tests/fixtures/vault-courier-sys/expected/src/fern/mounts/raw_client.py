

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.secrets_engine_config_response import SecretsEngineConfigResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SecretsEngineConfigResponse]:
        """
        Returns the configuration of a specific secret engine

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SecretsEngineConfigResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SecretsEngineConfigResponse,
                    parse_obj_as(
                        type_=SecretsEngineConfigResponse,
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

    def enable_secrets_engine(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        external_entropy_access: typing.Optional[bool] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        plugin_name: typing.Optional[str] = OMIT,
        plugin_version: typing.Optional[str] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Enable a new secrets engine at the given path.

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as `default_lease_ttl` and `max_lease_ttl`.

        description : typing.Optional[str]
            User-friendly description for this mount.

        external_entropy_access : typing.Optional[bool]
            Whether to give the mount access to Vault's external entropy.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        plugin_name : typing.Optional[str]
            Name of the plugin to mount based from the name registered in the plugin catalog.

        plugin_version : typing.Optional[str]
            The semantic version of the plugin to use, or image tag if `oci_image` is provided.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "passthrough"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
            method="POST",
            json={
                "config": config,
                "description": description,
                "external_entropy_access": external_entropy_access,
                "local": local,
                "options": options,
                "plugin_name": plugin_name,
                "plugin_version": plugin_version,
                "seal_wrap": seal_wrap,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def disable_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        disables the mount point specified in the URL

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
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


class AsyncRawMountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SecretsEngineConfigResponse]:
        """
        Returns the configuration of a specific secret engine

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SecretsEngineConfigResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SecretsEngineConfigResponse,
                    parse_obj_as(
                        type_=SecretsEngineConfigResponse,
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

    async def enable_secrets_engine(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        external_entropy_access: typing.Optional[bool] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        plugin_name: typing.Optional[str] = OMIT,
        plugin_version: typing.Optional[str] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Enable a new secrets engine at the given path.

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as `default_lease_ttl` and `max_lease_ttl`.

        description : typing.Optional[str]
            User-friendly description for this mount.

        external_entropy_access : typing.Optional[bool]
            Whether to give the mount access to Vault's external entropy.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        plugin_name : typing.Optional[str]
            Name of the plugin to mount based from the name registered in the plugin catalog.

        plugin_version : typing.Optional[str]
            The semantic version of the plugin to use, or image tag if `oci_image` is provided.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "passthrough"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
            method="POST",
            json={
                "config": config,
                "description": description,
                "external_entropy_access": external_entropy_access,
                "local": local,
                "options": options,
                "plugin_name": plugin_name,
                "plugin_version": plugin_version,
                "seal_wrap": seal_wrap,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def disable_secrets_engine(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        disables the mount point specified in the URL

        Parameters
        ----------
        path : str
            The path to mount to. Example: "aws/east"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/mounts/{encode_path_param(path)}",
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
