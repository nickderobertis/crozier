

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..types.base_response import BaseResponse
from ..types.compose_app import ComposeApp
from .types.compose_app_containers_response import ComposeAppContainersResponse
from .types.compose_app_logs_response import ComposeAppLogsResponse
from .types.my_compose_app_list_response import MyComposeAppListResponse
from .types.my_compose_app_response import MyComposeAppResponse
from .types.set_compose_app_status_request_body import SetComposeAppStatusRequestBody
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawComposeMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def my_compose_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MyComposeAppListResponse]:
        """
        TODO - add description

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MyComposeAppListResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "compose",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MyComposeAppListResponse,
                    parse_obj_as(
                        type_=MyComposeAppListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def install_compose_app(
        self,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BaseResponse]:
        """
        Install a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "compose",
            method="POST",
            params={
                "dry_run": dry_run,
                "check_port_conflict": check_port_conflict,
                "uncontrolled": uncontrolled,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def my_compose_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MyComposeAppResponse]:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the interpolated `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        > The difference between this and `/apps/{id}/compose` is that the compose detail returned has all environment variables interpolated. E.g. `$TZ` will be replaced by actual timezone text.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MyComposeAppResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MyComposeAppResponse,
                    parse_obj_as(
                        type_=MyComposeAppResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def apply_compose_app_settings(
        self,
        id: str,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BaseResponse]:
        """
        Apply settings to a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="PUT",
            params={
                "dry_run": dry_run,
                "check_port_conflict": check_port_conflict,
                "uncontrolled": uncontrolled,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def uninstall_compose_app(
        self,
        id: str,
        *,
        delete_config_folder: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BaseResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        delete_config_folder : typing.Optional[bool]
            Delete the config folder of the app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="DELETE",
            params={
                "delete_config_folder": delete_config_folder,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def update_compose_app(
        self, id: str, *, force: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BaseResponse]:
        """
        Update a ComposeApp to the latest version of the app in the AppStore.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="PATCH",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def set_compose_app_status(
        self,
        id: str,
        *,
        request: SetComposeAppStatusRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BaseResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : SetComposeAppStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/status",
            method="PUT",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def compose_app_containers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ComposeAppContainersResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComposeAppContainersResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/containers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComposeAppContainersResponse,
                    parse_obj_as(
                        type_=ComposeAppContainersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def compose_app_logs(
        self, id: str, *, lines: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ComposeAppLogsResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        lines : typing.Optional[int]
            Number of lines to show from the end of the logs for each compose app.

            - show all logs if `-1`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComposeAppLogsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "lines": lines,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComposeAppLogsResponse,
                    parse_obj_as(
                        type_=ComposeAppLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    def check_compose_app_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BaseResponse]:
        """
        By default this method simply check if the `port_map` of the compose app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/healthcheck",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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


class AsyncRawComposeMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def my_compose_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MyComposeAppListResponse]:
        """
        TODO - add description

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MyComposeAppListResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "compose",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MyComposeAppListResponse,
                    parse_obj_as(
                        type_=MyComposeAppListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def install_compose_app(
        self,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        Install a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "compose",
            method="POST",
            params={
                "dry_run": dry_run,
                "check_port_conflict": check_port_conflict,
                "uncontrolled": uncontrolled,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def my_compose_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MyComposeAppResponse]:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the interpolated `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        > The difference between this and `/apps/{id}/compose` is that the compose detail returned has all environment variables interpolated. E.g. `$TZ` will be replaced by actual timezone text.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MyComposeAppResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MyComposeAppResponse,
                    parse_obj_as(
                        type_=MyComposeAppResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def apply_compose_app_settings(
        self,
        id: str,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        Apply settings to a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="PUT",
            params={
                "dry_run": dry_run,
                "check_port_conflict": check_port_conflict,
                "uncontrolled": uncontrolled,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def uninstall_compose_app(
        self,
        id: str,
        *,
        delete_config_folder: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        delete_config_folder : typing.Optional[bool]
            Delete the config folder of the app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="DELETE",
            params={
                "delete_config_folder": delete_config_folder,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def update_compose_app(
        self, id: str, *, force: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        Update a ComposeApp to the latest version of the app in the AppStore.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}",
            method="PATCH",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def set_compose_app_status(
        self,
        id: str,
        *,
        request: SetComposeAppStatusRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : SetComposeAppStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/status",
            method="PUT",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def compose_app_containers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ComposeAppContainersResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComposeAppContainersResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/containers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComposeAppContainersResponse,
                    parse_obj_as(
                        type_=ComposeAppContainersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def compose_app_logs(
        self, id: str, *, lines: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ComposeAppLogsResponse]:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        lines : typing.Optional[int]
            Number of lines to show from the end of the logs for each compose app.

            - show all logs if `-1`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComposeAppLogsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "lines": lines,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComposeAppLogsResponse,
                    parse_obj_as(
                        type_=ComposeAppLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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

    async def check_compose_app_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BaseResponse]:
        """
        By default this method simply check if the `port_map` of the compose app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"compose/{encode_path_param(id)}/healthcheck",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseResponse,
                    parse_obj_as(
                        type_=BaseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BaseResponse,
                        parse_obj_as(
                            type_=BaseResponse,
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
