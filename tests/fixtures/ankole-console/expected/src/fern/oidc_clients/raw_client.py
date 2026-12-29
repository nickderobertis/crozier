

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.console_api_error_envelope import ConsoleApiErrorEnvelope
from ..types.logout_deliveries_response import LogoutDeliveriesResponse
from ..types.model_profile_write_request import ModelProfileWriteRequest
from ..types.oidc_client_list_response import OidcClientListResponse
from ..types.oidc_client_response import OidcClientResponse
from ..types.oidc_client_secret_response import OidcClientSecretResponse
from .types.oidc_client_create_request_scopes_item import OidcClientCreateRequestScopesItem
from .types.oidc_client_create_request_type import OidcClientCreateRequestType
from .types.oidc_client_update_request_scopes_item import OidcClientUpdateRequestScopesItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOidcClientsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ankole_web_oidc_client_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientResponse]
            OIDC Client
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def ankole_web_oidc_client_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientResponse]
            Deleted OIDC Client
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def ankole_web_oidc_client_controller_update(
        self,
        id: str,
        *,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_models: typing.Optional[typing.Dict[str, ModelProfileWriteRequest]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        scopes: typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        allow_insecure_local_logout : typing.Optional[bool]

        allowed_group_ids : typing.Optional[typing.Sequence[str]]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        allowed_models : typing.Optional[typing.Dict[str, ModelProfileWriteRequest]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        enabled : typing.Optional[bool]

        name : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        redirect_uris : typing.Optional[typing.Sequence[str]]

        scopes : typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientResponse]
            OIDC Client
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="PATCH",
            json={
                "allow_insecure_local_logout": allow_insecure_local_logout,
                "allowed_group_ids": allowed_group_ids,
                "allowed_identity_provider_ids": allowed_identity_provider_ids,
                "allowed_models": convert_and_respect_annotation_metadata(
                    object_=allowed_models, annotation=typing.Dict[str, ModelProfileWriteRequest], direction="write"
                ),
                "backchannel_logout_session_required": backchannel_logout_session_required,
                "backchannel_logout_uri": backchannel_logout_uri,
                "enabled": enabled,
                "name": name,
                "post_logout_redirect_uris": post_logout_redirect_uris,
                "redirect_uris": redirect_uris,
                "scopes": scopes,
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
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    def ankole_web_oidc_client_controller_rotate_secret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcClientSecretResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientSecretResponse]
            OIDC Client and one-time secret
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/secret-rotations",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientSecretResponse,
                    parse_obj_as(
                        type_=OidcClientSecretResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    def ankole_web_oidc_client_controller_logout_deliveries(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LogoutDeliveriesResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogoutDeliveriesResponse]
            Logout deliveries
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/logout-deliveries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogoutDeliveriesResponse,
                    parse_obj_as(
                        type_=LogoutDeliveriesResponse,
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

    def ankole_web_oidc_client_controller_retry_logout(
        self, id: str, delivery_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LogoutDeliveriesResponse]:
        """
        Parameters
        ----------
        id : str


        delivery_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogoutDeliveriesResponse]
            Logout deliveries
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/logout-deliveries/{encode_path_param(delivery_id)}/retries",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogoutDeliveriesResponse,
                    parse_obj_as(
                        type_=LogoutDeliveriesResponse,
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

    def ankole_web_oidc_client_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OidcClientListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientListResponse]
            OIDC Clients
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/oidc-clients",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientListResponse,
                    parse_obj_as(
                        type_=OidcClientListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    def ankole_web_oidc_client_controller_create(
        self,
        *,
        allowed_group_ids: typing.Sequence[str],
        allowed_models: typing.Dict[str, ModelProfileWriteRequest],
        enabled: bool,
        name: str,
        redirect_uris: typing.Sequence[str],
        scopes: typing.Sequence[OidcClientCreateRequestScopesItem],
        type: OidcClientCreateRequestType,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OidcClientSecretResponse]:
        """
        Parameters
        ----------
        allowed_group_ids : typing.Sequence[str]

        allowed_models : typing.Dict[str, ModelProfileWriteRequest]

        enabled : bool

        name : str

        redirect_uris : typing.Sequence[str]

        scopes : typing.Sequence[OidcClientCreateRequestScopesItem]

        type : OidcClientCreateRequestType

        allow_insecure_local_logout : typing.Optional[bool]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OidcClientSecretResponse]
            OIDC Client and one-time secret
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/oidc-clients",
            method="POST",
            json={
                "allow_insecure_local_logout": allow_insecure_local_logout,
                "allowed_group_ids": allowed_group_ids,
                "allowed_identity_provider_ids": allowed_identity_provider_ids,
                "allowed_models": convert_and_respect_annotation_metadata(
                    object_=allowed_models, annotation=typing.Dict[str, ModelProfileWriteRequest], direction="write"
                ),
                "backchannel_logout_session_required": backchannel_logout_session_required,
                "backchannel_logout_uri": backchannel_logout_uri,
                "enabled": enabled,
                "name": name,
                "post_logout_redirect_uris": post_logout_redirect_uris,
                "redirect_uris": redirect_uris,
                "scopes": scopes,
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
                _data = typing.cast(
                    OidcClientSecretResponse,
                    parse_obj_as(
                        type_=OidcClientSecretResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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


class AsyncRawOidcClientsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ankole_web_oidc_client_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientResponse]
            OIDC Client
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def ankole_web_oidc_client_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientResponse]
            Deleted OIDC Client
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def ankole_web_oidc_client_controller_update(
        self,
        id: str,
        *,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_models: typing.Optional[typing.Dict[str, ModelProfileWriteRequest]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        scopes: typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OidcClientResponse]:
        """
        Parameters
        ----------
        id : str


        allow_insecure_local_logout : typing.Optional[bool]

        allowed_group_ids : typing.Optional[typing.Sequence[str]]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        allowed_models : typing.Optional[typing.Dict[str, ModelProfileWriteRequest]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        enabled : typing.Optional[bool]

        name : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        redirect_uris : typing.Optional[typing.Sequence[str]]

        scopes : typing.Optional[typing.Sequence[OidcClientUpdateRequestScopesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientResponse]
            OIDC Client
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}",
            method="PATCH",
            json={
                "allow_insecure_local_logout": allow_insecure_local_logout,
                "allowed_group_ids": allowed_group_ids,
                "allowed_identity_provider_ids": allowed_identity_provider_ids,
                "allowed_models": convert_and_respect_annotation_metadata(
                    object_=allowed_models, annotation=typing.Dict[str, ModelProfileWriteRequest], direction="write"
                ),
                "backchannel_logout_session_required": backchannel_logout_session_required,
                "backchannel_logout_uri": backchannel_logout_uri,
                "enabled": enabled,
                "name": name,
                "post_logout_redirect_uris": post_logout_redirect_uris,
                "redirect_uris": redirect_uris,
                "scopes": scopes,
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
                    OidcClientResponse,
                    parse_obj_as(
                        type_=OidcClientResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    async def ankole_web_oidc_client_controller_rotate_secret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcClientSecretResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientSecretResponse]
            OIDC Client and one-time secret
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/secret-rotations",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientSecretResponse,
                    parse_obj_as(
                        type_=OidcClientSecretResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    async def ankole_web_oidc_client_controller_logout_deliveries(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LogoutDeliveriesResponse]:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogoutDeliveriesResponse]
            Logout deliveries
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/logout-deliveries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogoutDeliveriesResponse,
                    parse_obj_as(
                        type_=LogoutDeliveriesResponse,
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

    async def ankole_web_oidc_client_controller_retry_logout(
        self, id: str, delivery_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LogoutDeliveriesResponse]:
        """
        Parameters
        ----------
        id : str


        delivery_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogoutDeliveriesResponse]
            Logout deliveries
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/oidc-clients/{encode_path_param(id)}/logout-deliveries/{encode_path_param(delivery_id)}/retries",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogoutDeliveriesResponse,
                    parse_obj_as(
                        type_=LogoutDeliveriesResponse,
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

    async def ankole_web_oidc_client_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OidcClientListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientListResponse]
            OIDC Clients
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/oidc-clients",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OidcClientListResponse,
                    parse_obj_as(
                        type_=OidcClientListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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

    async def ankole_web_oidc_client_controller_create(
        self,
        *,
        allowed_group_ids: typing.Sequence[str],
        allowed_models: typing.Dict[str, ModelProfileWriteRequest],
        enabled: bool,
        name: str,
        redirect_uris: typing.Sequence[str],
        scopes: typing.Sequence[OidcClientCreateRequestScopesItem],
        type: OidcClientCreateRequestType,
        allow_insecure_local_logout: typing.Optional[bool] = OMIT,
        allowed_identity_provider_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        backchannel_logout_session_required: typing.Optional[bool] = OMIT,
        backchannel_logout_uri: typing.Optional[str] = OMIT,
        post_logout_redirect_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OidcClientSecretResponse]:
        """
        Parameters
        ----------
        allowed_group_ids : typing.Sequence[str]

        allowed_models : typing.Dict[str, ModelProfileWriteRequest]

        enabled : bool

        name : str

        redirect_uris : typing.Sequence[str]

        scopes : typing.Sequence[OidcClientCreateRequestScopesItem]

        type : OidcClientCreateRequestType

        allow_insecure_local_logout : typing.Optional[bool]

        allowed_identity_provider_ids : typing.Optional[typing.Sequence[str]]

        backchannel_logout_session_required : typing.Optional[bool]

        backchannel_logout_uri : typing.Optional[str]

        post_logout_redirect_uris : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OidcClientSecretResponse]
            OIDC Client and one-time secret
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/oidc-clients",
            method="POST",
            json={
                "allow_insecure_local_logout": allow_insecure_local_logout,
                "allowed_group_ids": allowed_group_ids,
                "allowed_identity_provider_ids": allowed_identity_provider_ids,
                "allowed_models": convert_and_respect_annotation_metadata(
                    object_=allowed_models, annotation=typing.Dict[str, ModelProfileWriteRequest], direction="write"
                ),
                "backchannel_logout_session_required": backchannel_logout_session_required,
                "backchannel_logout_uri": backchannel_logout_uri,
                "enabled": enabled,
                "name": name,
                "post_logout_redirect_uris": post_logout_redirect_uris,
                "redirect_uris": redirect_uris,
                "scopes": scopes,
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
                _data = typing.cast(
                    OidcClientSecretResponse,
                    parse_obj_as(
                        type_=OidcClientSecretResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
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
