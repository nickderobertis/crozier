

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.read_auth_method_response import ReadAuthMethodResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReadAuthMethodResponse]:
        """
        This endpoints returns the configuration of the auth method at the given path. This endpoint requires `sudo` capability on the final path, but the same functionality can be achieved without sudo via `sys/mounts/auth/[auth-path]`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadAuthMethodResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadAuthMethodResponse,
                    parse_obj_as(
                        type_=ReadAuthMethodResponse,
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

    def enable_method(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        After enabling, the auth method can be accessed and configured via the auth path specified as part of the URL. This auth path will be nested under the auth prefix.

        For example, enable the "foo" auth method will make it accessible at `/auth/foo`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as plugin_name.

        description : typing.Optional[str]
            User-friendly description for this credential backend.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "userpass"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
            method="POST",
            json={
                "config": config,
                "description": description,
                "local": local,
                "options": options,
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

    def disable_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        This endpoint disables the auth method at the given auth path. This endpoint requires sudo capability in addition to any path-specific capabilities.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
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


class AsyncRawAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReadAuthMethodResponse]:
        """
        This endpoints returns the configuration of the auth method at the given path. This endpoint requires `sudo` capability on the final path, but the same functionality can be achieved without sudo via `sys/mounts/auth/[auth-path]`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadAuthMethodResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadAuthMethodResponse,
                    parse_obj_as(
                        type_=ReadAuthMethodResponse,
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

    async def enable_method(
        self,
        path: str,
        *,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        local: typing.Optional[bool] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        seal_wrap: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        After enabling, the auth method can be accessed and configured via the auth path specified as part of the URL. This auth path will be nested under the auth prefix.

        For example, enable the "foo" auth method will make it accessible at `/auth/foo`.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Configuration for this mount, such as plugin_name.

        description : typing.Optional[str]
            User-friendly description for this credential backend.

        local : typing.Optional[bool]
            Mark the mount as a local mount, which is not replicated and is unaffected by replication.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            The options to pass into the backend. Should be a json object with string keys and values.

        seal_wrap : typing.Optional[bool]
            Whether to turn on seal wrapping for the mount.

        type : typing.Optional[str]
            The type of the backend. Example: "userpass"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
            method="POST",
            json={
                "config": config,
                "description": description,
                "local": local,
                "options": options,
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

    async def disable_method(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        This endpoint disables the auth method at the given auth path. This endpoint requires sudo capability in addition to any path-specific capabilities.

        Parameters
        ----------
        path : str
            The path to mount to. Cannot be delimited. Example: "user"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sys/auth/{encode_path_param(path)}",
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
