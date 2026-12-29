

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..types.error_dto import ErrorDto
from ..types.runtime_config_dto import RuntimeConfigDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def config_controller_get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RuntimeConfigDto]:
        """
        Retrieve dynamic settings for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeConfigDto,
                    parse_obj_as(
                        type_=RuntimeConfigDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def config_controller_update_settings(
        self,
        *,
        gaia_x_support: bool,
        title: str,
        accept_unauthenticated_credential_requests: bool,
        issue_mobile_credentials: bool,
        issue_debug_credentials: bool,
        color: str,
        dark_theme_url: typing.Optional[str] = OMIT,
        light_theme_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeConfigDto]:
        """
        Update the dynamic settings for this wallet

        Parameters
        ----------
        gaia_x_support : bool

        title : str

        accept_unauthenticated_credential_requests : bool

        issue_mobile_credentials : bool

        issue_debug_credentials : bool

        color : str

        dark_theme_url : typing.Optional[str]

        light_theme_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/settings/update",
            method="POST",
            json={
                "gaiaXSupport": gaia_x_support,
                "title": title,
                "acceptUnauthenticatedCredentialRequests": accept_unauthenticated_credential_requests,
                "issueMobileCredentials": issue_mobile_credentials,
                "issueDebugCredentials": issue_debug_credentials,
                "color": color,
                "darkThemeUrl": dark_theme_url,
                "lightThemeUrl": light_theme_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeConfigDto,
                    parse_obj_as(
                        type_=RuntimeConfigDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def config_controller_upload_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Uploads logo for the control plane, receive a base64 encoded url.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/settings/upload",
            method="POST",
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


class AsyncRawSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def config_controller_get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RuntimeConfigDto]:
        """
        Retrieve dynamic settings for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeConfigDto,
                    parse_obj_as(
                        type_=RuntimeConfigDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def config_controller_update_settings(
        self,
        *,
        gaia_x_support: bool,
        title: str,
        accept_unauthenticated_credential_requests: bool,
        issue_mobile_credentials: bool,
        issue_debug_credentials: bool,
        color: str,
        dark_theme_url: typing.Optional[str] = OMIT,
        light_theme_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeConfigDto]:
        """
        Update the dynamic settings for this wallet

        Parameters
        ----------
        gaia_x_support : bool

        title : str

        accept_unauthenticated_credential_requests : bool

        issue_mobile_credentials : bool

        issue_debug_credentials : bool

        color : str

        dark_theme_url : typing.Optional[str]

        light_theme_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/settings/update",
            method="POST",
            json={
                "gaiaXSupport": gaia_x_support,
                "title": title,
                "acceptUnauthenticatedCredentialRequests": accept_unauthenticated_credential_requests,
                "issueMobileCredentials": issue_mobile_credentials,
                "issueDebugCredentials": issue_debug_credentials,
                "color": color,
                "darkThemeUrl": dark_theme_url,
                "lightThemeUrl": light_theme_url,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeConfigDto,
                    parse_obj_as(
                        type_=RuntimeConfigDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def config_controller_upload_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Uploads logo for the control plane, receive a base64 encoded url.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/settings/upload",
            method="POST",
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
