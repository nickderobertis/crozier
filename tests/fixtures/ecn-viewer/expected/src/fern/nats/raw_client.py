

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.nats_account_response import NatsAccountResponse
from ..types.nats_account_rule_list_response import NatsAccountRuleListResponse
from ..types.nats_account_rule_payload import NatsAccountRulePayload
from ..types.nats_account_rule_payload_exports_item import NatsAccountRulePayloadExportsItem
from ..types.nats_account_rule_payload_imports_item import NatsAccountRulePayloadImportsItem
from ..types.nats_account_rule_payload_response_permissions import NatsAccountRulePayloadResponsePermissions
from ..types.nats_accounts_list_response import NatsAccountsListResponse
from ..types.nats_all_users_list_response import NatsAllUsersListResponse
from ..types.nats_bootstrap_response import NatsBootstrapResponse
from ..types.nats_creds_response import NatsCredsResponse
from ..types.nats_hub_response import NatsHubResponse
from ..types.nats_operator_response import NatsOperatorResponse
from ..types.nats_user_response import NatsUserResponse
from ..types.nats_user_rule_list_response import NatsUserRuleListResponse
from ..types.nats_user_rule_payload import NatsUserRulePayload
from ..types.nats_user_rule_payload_allowed_connection_types_item import NatsUserRulePayloadAllowedConnectionTypesItem
from ..types.nats_user_rule_payload_times_item import NatsUserRulePayloadTimesItem
from ..types.nats_users_list_response import NatsUsersListResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsOperatorResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsOperatorResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/operator",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsOperatorResponse,
                    parse_obj_as(
                        type_=NatsOperatorResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rotate_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsOperatorResponse]:
        """
        Schedules account/user re-sign and resolver reconciliation in background after operator rotation is accepted.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsOperatorResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/operator/rotate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsOperatorResponse,
                    parse_obj_as(
                        type_=NatsOperatorResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_nats_bootstrap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsBootstrapResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsBootstrapResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/bootstrap",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsBootstrapResponse,
                    parse_obj_as(
                        type_=NatsBootstrapResponse,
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

    def get_nats_hub(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[NatsHubResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsHubResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/hub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsHubResponse,
                    parse_obj_as(
                        type_=NatsHubResponse,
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

    def upsert_nats_hub(
        self,
        *,
        host: str,
        server_port: typing.Optional[int] = OMIT,
        cluster_port: typing.Optional[int] = OMIT,
        leaf_port: typing.Optional[int] = OMIT,
        mqtt_port: typing.Optional[int] = OMIT,
        http_port: typing.Optional[int] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsHubResponse]:
        """
        Parameters
        ----------
        host : str

        server_port : typing.Optional[int]

        cluster_port : typing.Optional[int]

        leaf_port : typing.Optional[int]

        mqtt_port : typing.Optional[int]

        http_port : typing.Optional[int]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsHubResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/hub",
            method="PUT",
            json={
                "host": host,
                "serverPort": server_port,
                "clusterPort": cluster_port,
                "leafPort": leaf_port,
                "mqttPort": mqtt_port,
                "httpPort": http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsHubResponse,
                    parse_obj_as(
                        type_=NatsHubResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_all_nats_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsAllUsersListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAllUsersListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAllUsersListResponse,
                    parse_obj_as(
                        type_=NatsAllUsersListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_nats_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsAccountsListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAccountsListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountsListResponse,
                    parse_obj_as(
                        type_=NatsAccountsListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_nats_account_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsAccountResponse]:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAccountResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountResponse,
                    parse_obj_as(
                        type_=NatsAccountResponse,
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

    def ensure_nats_account_by_app(
        self,
        app_name: str,
        *,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsAccountResponse]:
        """
        Parameters
        ----------
        app_name : str

        nats_rule : typing.Optional[str]
            Account rule name (defaults to default-account if omitted)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAccountResponse]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}",
            method="POST",
            json={
                "natsRule": nats_rule,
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
                    NatsAccountResponse,
                    parse_obj_as(
                        type_=NatsAccountResponse,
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

    def list_nats_users_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsUsersListResponse]:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsUsersListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUsersListResponse,
                    parse_obj_as(
                        type_=NatsUsersListResponse,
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

    def create_nats_user_by_app(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsUserResponse]:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsUserResponse]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users",
            method="POST",
            json={
                "name": name,
                "expiresIn": expires_in,
                "natsRule": nats_rule,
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
                    NatsUserResponse,
                    parse_obj_as(
                        type_=NatsUserResponse,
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

    def get_nats_user_creds(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsCredsResponse]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsCredsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users/{encode_path_param(user_name)}/creds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsCredsResponse,
                    parse_obj_as(
                        type_=NatsCredsResponse,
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

    def delete_nats_user_by_app(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users/{encode_path_param(user_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def create_nats_mqtt_bearer(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsUserResponse]:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsUserResponse]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/mqtt-bearer",
            method="POST",
            json={
                "name": name,
                "expiresIn": expires_in,
                "natsRule": nats_rule,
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
                    NatsUserResponse,
                    parse_obj_as(
                        type_=NatsUserResponse,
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

    def delete_nats_mqtt_bearer(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/mqtt-bearer/{encode_path_param(user_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def list_nats_account_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsAccountRuleListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAccountRuleListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/account-rules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountRuleListResponse,
                    parse_obj_as(
                        type_=NatsAccountRuleListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_nats_account_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsAccountRulePayload]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsAccountRulePayload]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/account-rules",
            method="POST",
            json={
                "name": name,
                "description": description,
                "infoUrl": info_url,
                "maxConnections": max_connections,
                "maxLeafNodeConnections": max_leaf_node_connections,
                "maxData": max_data,
                "maxExports": max_exports,
                "maxImports": max_imports,
                "maxMsgPayload": max_msg_payload,
                "maxSubscriptions": max_subscriptions,
                "exportsAllowWildcards": exports_allow_wildcards,
                "disallowBearer": disallow_bearer,
                "responsePermissions": convert_and_respect_annotation_metadata(
                    object_=response_permissions,
                    annotation=NatsAccountRulePayloadResponsePermissions,
                    direction="write",
                ),
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "imports": convert_and_respect_annotation_metadata(
                    object_=imports, annotation=typing.Sequence[NatsAccountRulePayloadImportsItem], direction="write"
                ),
                "exports": convert_and_respect_annotation_metadata(
                    object_=exports, annotation=typing.Sequence[NatsAccountRulePayloadExportsItem], direction="write"
                ),
                "memStorage": mem_storage,
                "diskStorage": disk_storage,
                "streams": streams,
                "consumer": consumer,
                "maxAckPending": max_ack_pending,
                "memMaxStreamBytes": mem_max_stream_bytes,
                "diskMaxStreamBytes": disk_max_stream_bytes,
                "maxBytesRequired": max_bytes_required,
                "tieredLimits": tiered_limits,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountRulePayload,
                    parse_obj_as(
                        type_=NatsAccountRulePayload,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_nats_account_rule_yaml(
        self,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        nats_account_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/account-rules/yaml",
            method="POST",
            data={},
            files={
                **({"natsAccountRule": nats_account_rule} if nats_account_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_nats_account_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Rebinds applications using this rule to default rule and schedules account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/account-rules/{encode_path_param(rule_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def update_nats_account_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/account-rules/{encode_path_param(rule_name)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "infoUrl": info_url,
                "maxConnections": max_connections,
                "maxLeafNodeConnections": max_leaf_node_connections,
                "maxData": max_data,
                "maxExports": max_exports,
                "maxImports": max_imports,
                "maxMsgPayload": max_msg_payload,
                "maxSubscriptions": max_subscriptions,
                "exportsAllowWildcards": exports_allow_wildcards,
                "disallowBearer": disallow_bearer,
                "responsePermissions": convert_and_respect_annotation_metadata(
                    object_=response_permissions,
                    annotation=NatsAccountRulePayloadResponsePermissions,
                    direction="write",
                ),
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "imports": convert_and_respect_annotation_metadata(
                    object_=imports, annotation=typing.Sequence[NatsAccountRulePayloadImportsItem], direction="write"
                ),
                "exports": convert_and_respect_annotation_metadata(
                    object_=exports, annotation=typing.Sequence[NatsAccountRulePayloadExportsItem], direction="write"
                ),
                "memStorage": mem_storage,
                "diskStorage": disk_storage,
                "streams": streams,
                "consumer": consumer,
                "maxAckPending": max_ack_pending,
                "memMaxStreamBytes": mem_max_stream_bytes,
                "diskMaxStreamBytes": disk_max_stream_bytes,
                "maxBytesRequired": max_bytes_required,
                "tieredLimits": tiered_limits,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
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

    def update_nats_account_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_account_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/account-rules/yaml/{encode_path_param(rule_name)}",
            method="PATCH",
            data={},
            files={
                **({"natsAccountRule": nats_account_rule} if nats_account_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def list_nats_user_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NatsUserRuleListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsUserRuleListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/user-rules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUserRuleListResponse,
                    parse_obj_as(
                        type_=NatsUserRuleListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_nats_user_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NatsUserRulePayload]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NatsUserRulePayload]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/user-rules",
            method="POST",
            json={
                "name": name,
                "description": description,
                "maxSubscriptions": max_subscriptions,
                "maxPayload": max_payload,
                "maxData": max_data,
                "bearerToken": bearer_token,
                "proxyRequired": proxy_required,
                "allowedConnectionTypes": allowed_connection_types,
                "src": src,
                "times": convert_and_respect_annotation_metadata(
                    object_=times, annotation=typing.Sequence[NatsUserRulePayloadTimesItem], direction="write"
                ),
                "timesLocation": times_location,
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
                "tags": tags,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUserRulePayload,
                    parse_obj_as(
                        type_=NatsUserRulePayload,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_nats_user_rule_yaml(
        self,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        nats_user_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "nats/user-rules/yaml",
            method="POST",
            data={},
            files={
                **({"natsUserRule": nats_user_rule} if nats_user_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_nats_user_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Rebinds microservices using this rule to default rule and schedules user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/user-rules/{encode_path_param(rule_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def update_nats_user_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/user-rules/{encode_path_param(rule_name)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "maxSubscriptions": max_subscriptions,
                "maxPayload": max_payload,
                "maxData": max_data,
                "bearerToken": bearer_token,
                "proxyRequired": proxy_required,
                "allowedConnectionTypes": allowed_connection_types,
                "src": src,
                "times": convert_and_respect_annotation_metadata(
                    object_=times, annotation=typing.Sequence[NatsUserRulePayloadTimesItem], direction="write"
                ),
                "timesLocation": times_location,
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
                "tags": tags,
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

    def update_nats_user_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_user_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nats/user-rules/yaml/{encode_path_param(rule_name)}",
            method="PATCH",
            data={},
            files={
                **({"natsUserRule": nats_user_rule} if nats_user_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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


class AsyncRawNatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsOperatorResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsOperatorResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/operator",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsOperatorResponse,
                    parse_obj_as(
                        type_=NatsOperatorResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rotate_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsOperatorResponse]:
        """
        Schedules account/user re-sign and resolver reconciliation in background after operator rotation is accepted.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsOperatorResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/operator/rotate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsOperatorResponse,
                    parse_obj_as(
                        type_=NatsOperatorResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_nats_bootstrap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsBootstrapResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsBootstrapResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/bootstrap",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsBootstrapResponse,
                    parse_obj_as(
                        type_=NatsBootstrapResponse,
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

    async def get_nats_hub(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsHubResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsHubResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/hub",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsHubResponse,
                    parse_obj_as(
                        type_=NatsHubResponse,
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

    async def upsert_nats_hub(
        self,
        *,
        host: str,
        server_port: typing.Optional[int] = OMIT,
        cluster_port: typing.Optional[int] = OMIT,
        leaf_port: typing.Optional[int] = OMIT,
        mqtt_port: typing.Optional[int] = OMIT,
        http_port: typing.Optional[int] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsHubResponse]:
        """
        Parameters
        ----------
        host : str

        server_port : typing.Optional[int]

        cluster_port : typing.Optional[int]

        leaf_port : typing.Optional[int]

        mqtt_port : typing.Optional[int]

        http_port : typing.Optional[int]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsHubResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/hub",
            method="PUT",
            json={
                "host": host,
                "serverPort": server_port,
                "clusterPort": cluster_port,
                "leafPort": leaf_port,
                "mqttPort": mqtt_port,
                "httpPort": http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsHubResponse,
                    parse_obj_as(
                        type_=NatsHubResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_all_nats_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsAllUsersListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAllUsersListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAllUsersListResponse,
                    parse_obj_as(
                        type_=NatsAllUsersListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_nats_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsAccountsListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAccountsListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountsListResponse,
                    parse_obj_as(
                        type_=NatsAccountsListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_nats_account_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsAccountResponse]:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAccountResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountResponse,
                    parse_obj_as(
                        type_=NatsAccountResponse,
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

    async def ensure_nats_account_by_app(
        self,
        app_name: str,
        *,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsAccountResponse]:
        """
        Parameters
        ----------
        app_name : str

        nats_rule : typing.Optional[str]
            Account rule name (defaults to default-account if omitted)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAccountResponse]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}",
            method="POST",
            json={
                "natsRule": nats_rule,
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
                    NatsAccountResponse,
                    parse_obj_as(
                        type_=NatsAccountResponse,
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

    async def list_nats_users_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsUsersListResponse]:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsUsersListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUsersListResponse,
                    parse_obj_as(
                        type_=NatsUsersListResponse,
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

    async def create_nats_user_by_app(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsUserResponse]:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsUserResponse]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users",
            method="POST",
            json={
                "name": name,
                "expiresIn": expires_in,
                "natsRule": nats_rule,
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
                    NatsUserResponse,
                    parse_obj_as(
                        type_=NatsUserResponse,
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

    async def get_nats_user_creds(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsCredsResponse]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsCredsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users/{encode_path_param(user_name)}/creds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsCredsResponse,
                    parse_obj_as(
                        type_=NatsCredsResponse,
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

    async def delete_nats_user_by_app(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/users/{encode_path_param(user_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def create_nats_mqtt_bearer(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsUserResponse]:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsUserResponse]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/mqtt-bearer",
            method="POST",
            json={
                "name": name,
                "expiresIn": expires_in,
                "natsRule": nats_rule,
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
                    NatsUserResponse,
                    parse_obj_as(
                        type_=NatsUserResponse,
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

    async def delete_nats_mqtt_bearer(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/accounts/{encode_path_param(app_name)}/mqtt-bearer/{encode_path_param(user_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def list_nats_account_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsAccountRuleListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAccountRuleListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/account-rules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountRuleListResponse,
                    parse_obj_as(
                        type_=NatsAccountRuleListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_nats_account_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsAccountRulePayload]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsAccountRulePayload]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/account-rules",
            method="POST",
            json={
                "name": name,
                "description": description,
                "infoUrl": info_url,
                "maxConnections": max_connections,
                "maxLeafNodeConnections": max_leaf_node_connections,
                "maxData": max_data,
                "maxExports": max_exports,
                "maxImports": max_imports,
                "maxMsgPayload": max_msg_payload,
                "maxSubscriptions": max_subscriptions,
                "exportsAllowWildcards": exports_allow_wildcards,
                "disallowBearer": disallow_bearer,
                "responsePermissions": convert_and_respect_annotation_metadata(
                    object_=response_permissions,
                    annotation=NatsAccountRulePayloadResponsePermissions,
                    direction="write",
                ),
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "imports": convert_and_respect_annotation_metadata(
                    object_=imports, annotation=typing.Sequence[NatsAccountRulePayloadImportsItem], direction="write"
                ),
                "exports": convert_and_respect_annotation_metadata(
                    object_=exports, annotation=typing.Sequence[NatsAccountRulePayloadExportsItem], direction="write"
                ),
                "memStorage": mem_storage,
                "diskStorage": disk_storage,
                "streams": streams,
                "consumer": consumer,
                "maxAckPending": max_ack_pending,
                "memMaxStreamBytes": mem_max_stream_bytes,
                "diskMaxStreamBytes": disk_max_stream_bytes,
                "maxBytesRequired": max_bytes_required,
                "tieredLimits": tiered_limits,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsAccountRulePayload,
                    parse_obj_as(
                        type_=NatsAccountRulePayload,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_nats_account_rule_yaml(
        self,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        nats_account_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/account-rules/yaml",
            method="POST",
            data={},
            files={
                **({"natsAccountRule": nats_account_rule} if nats_account_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_nats_account_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Rebinds applications using this rule to default rule and schedules account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/account-rules/{encode_path_param(rule_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def update_nats_account_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/account-rules/{encode_path_param(rule_name)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "infoUrl": info_url,
                "maxConnections": max_connections,
                "maxLeafNodeConnections": max_leaf_node_connections,
                "maxData": max_data,
                "maxExports": max_exports,
                "maxImports": max_imports,
                "maxMsgPayload": max_msg_payload,
                "maxSubscriptions": max_subscriptions,
                "exportsAllowWildcards": exports_allow_wildcards,
                "disallowBearer": disallow_bearer,
                "responsePermissions": convert_and_respect_annotation_metadata(
                    object_=response_permissions,
                    annotation=NatsAccountRulePayloadResponsePermissions,
                    direction="write",
                ),
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "imports": convert_and_respect_annotation_metadata(
                    object_=imports, annotation=typing.Sequence[NatsAccountRulePayloadImportsItem], direction="write"
                ),
                "exports": convert_and_respect_annotation_metadata(
                    object_=exports, annotation=typing.Sequence[NatsAccountRulePayloadExportsItem], direction="write"
                ),
                "memStorage": mem_storage,
                "diskStorage": disk_storage,
                "streams": streams,
                "consumer": consumer,
                "maxAckPending": max_ack_pending,
                "memMaxStreamBytes": mem_max_stream_bytes,
                "diskMaxStreamBytes": disk_max_stream_bytes,
                "maxBytesRequired": max_bytes_required,
                "tieredLimits": tiered_limits,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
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

    async def update_nats_account_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_account_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/account-rules/yaml/{encode_path_param(rule_name)}",
            method="PATCH",
            data={},
            files={
                **({"natsAccountRule": nats_account_rule} if nats_account_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def list_nats_user_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NatsUserRuleListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsUserRuleListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/user-rules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUserRuleListResponse,
                    parse_obj_as(
                        type_=NatsUserRuleListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_nats_user_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NatsUserRulePayload]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NatsUserRulePayload]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/user-rules",
            method="POST",
            json={
                "name": name,
                "description": description,
                "maxSubscriptions": max_subscriptions,
                "maxPayload": max_payload,
                "maxData": max_data,
                "bearerToken": bearer_token,
                "proxyRequired": proxy_required,
                "allowedConnectionTypes": allowed_connection_types,
                "src": src,
                "times": convert_and_respect_annotation_metadata(
                    object_=times, annotation=typing.Sequence[NatsUserRulePayloadTimesItem], direction="write"
                ),
                "timesLocation": times_location,
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
                "tags": tags,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NatsUserRulePayload,
                    parse_obj_as(
                        type_=NatsUserRulePayload,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_nats_user_rule_yaml(
        self,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        nats_user_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nats/user-rules/yaml",
            method="POST",
            data={},
            files={
                **({"natsUserRule": nats_user_rule} if nats_user_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_nats_user_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Rebinds microservices using this rule to default rule and schedules user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/user-rules/{encode_path_param(rule_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def update_nats_user_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/user-rules/{encode_path_param(rule_name)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "maxSubscriptions": max_subscriptions,
                "maxPayload": max_payload,
                "maxData": max_data,
                "bearerToken": bearer_token,
                "proxyRequired": proxy_required,
                "allowedConnectionTypes": allowed_connection_types,
                "src": src,
                "times": convert_and_respect_annotation_metadata(
                    object_=times, annotation=typing.Sequence[NatsUserRulePayloadTimesItem], direction="write"
                ),
                "timesLocation": times_location,
                "respMax": resp_max,
                "respTtl": resp_ttl,
                "pubAllow": pub_allow,
                "pubDeny": pub_deny,
                "subAllow": sub_allow,
                "subDeny": sub_deny,
                "tags": tags,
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

    async def update_nats_user_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_user_rule : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nats/user-rules/yaml/{encode_path_param(rule_name)}",
            method="PATCH",
            data={},
            files={
                **({"natsUserRule": nats_user_rule} if nats_user_rule is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
