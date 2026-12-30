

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
from ..types.api_response_connection_modify_result import ApiResponseConnectionModifyResult
from ..types.api_response_data_feed import ApiResponseDataFeed
from ..types.api_response_input import ApiResponseInput
from ..types.api_response_input_metric import ApiResponseInputMetric
from ..types.api_response_map_string_integer import ApiResponseMapStringInteger
from ..types.api_response_messaging_config_info import ApiResponseMessagingConfigInfo
from ..types.api_response_sorted_set_input_metric import ApiResponseSortedSetInputMetric
from ..types.api_response_string import ApiResponseString
from ..types.data_feed_auth import DataFeedAuth
from ..types.filter import Filter
from ..types.input_auth import InputAuth
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubmissionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def modify_input(
        self,
        id: str,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseConnectionModifyResult]:
        """
        Parameters
        ----------
        id : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseConnectionModifyResult]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(id)}",
            method="PUT",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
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
                    ApiResponseConnectionModifyResult,
                    parse_obj_as(
                        type_=ApiResponseConnectionModifyResult,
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

    def enable_store_forward_chat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/enable",
            method="PUT",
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

    def disable_store_forward_chat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/disable",
            method="PUT",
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

    def get_config_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMessagingConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMessagingConfigInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMessagingConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseMessagingConfigInfo,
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

    def modify_config_info(
        self,
        *,
        latest_sa: typing.Optional[bool] = OMIT,
        num_db_connections: typing.Optional[int] = OMIT,
        num_auto_db_connections: typing.Optional[int] = OMIT,
        connection_pool_auto_size: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        db_username: typing.Optional[str] = OMIT,
        db_password: typing.Optional[str] = OMIT,
        db_url: typing.Optional[str] = OMIT,
        ssl_enabled: typing.Optional[bool] = OMIT,
        ssl_mode: typing.Optional[str] = OMIT,
        ssl_cert: typing.Optional[str] = OMIT,
        ssl_key: typing.Optional[str] = OMIT,
        ssl_root_cert: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        latest_sa : typing.Optional[bool]

        num_db_connections : typing.Optional[int]

        num_auto_db_connections : typing.Optional[int]

        connection_pool_auto_size : typing.Optional[bool]

        archive : typing.Optional[bool]

        db_username : typing.Optional[str]

        db_password : typing.Optional[str]

        db_url : typing.Optional[str]

        ssl_enabled : typing.Optional[bool]

        ssl_mode : typing.Optional[str]

        ssl_cert : typing.Optional[str]

        ssl_key : typing.Optional[str]

        ssl_root_cert : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/config",
            method="PUT",
            json={
                "latestSA": latest_sa,
                "numDbConnections": num_db_connections,
                "numAutoDbConnections": num_auto_db_connections,
                "connectionPoolAutoSize": connection_pool_auto_size,
                "archive": archive,
                "dbUsername": db_username,
                "dbPassword": db_password,
                "dbUrl": db_url,
                "sslEnabled": ssl_enabled,
                "sslMode": ssl_mode,
                "sslCert": ssl_cert,
                "sslKey": ssl_key,
                "sslRootCert": ssl_root_cert,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def get_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    def modify_data_feed(
        self,
        name_: str,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name_ : str

        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name_)}",
            method="PUT",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
                "uuid": uuid_,
                "type": type,
                "tag": tag,
                "sync": sync,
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
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    def delete_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    def get_input_metrics(
        self,
        *,
        exclude_data_feeds: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSortedSetInputMetric]:
        """
        Parameters
        ----------
        exclude_data_feeds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSortedSetInputMetric]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs",
            method="GET",
            params={
                "excludeDataFeeds": exclude_data_feeds,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetInputMetric,
                    parse_obj_as(
                        type_=ApiResponseSortedSetInputMetric,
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

    def create_input(
        self,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseInput]:
        """
        Parameters
        ----------
        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseInput]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs",
            method="POST",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInput,
                    parse_obj_as(
                        type_=ApiResponseInput,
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

    def create_data_feed(
        self,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds",
            method="POST",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
                "uuid": uuid_,
                "type": type,
                "tag": tag,
                "sync": sync,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    def get_input_metric(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseInputMetric]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseInputMetric]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInputMetric,
                    parse_obj_as(
                        type_=ApiResponseInputMetric,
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

    def deolete_input(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseInput]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseInput]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInput,
                    parse_obj_as(
                        type_=ApiResponseInput,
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

    def is_store_forward_chat_enabled(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/enabled",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    def get_database_cot_counts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMapStringInteger]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapStringInteger]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/database/cotCount",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapStringInteger,
                    parse_obj_as(
                        type_=ApiResponseMapStringInteger,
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


class AsyncRawSubmissionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def modify_input(
        self,
        id: str,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseConnectionModifyResult]:
        """
        Parameters
        ----------
        id : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseConnectionModifyResult]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(id)}",
            method="PUT",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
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
                    ApiResponseConnectionModifyResult,
                    parse_obj_as(
                        type_=ApiResponseConnectionModifyResult,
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

    async def enable_store_forward_chat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/enable",
            method="PUT",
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

    async def disable_store_forward_chat(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/disable",
            method="PUT",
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

    async def get_config_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMessagingConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMessagingConfigInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMessagingConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseMessagingConfigInfo,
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

    async def modify_config_info(
        self,
        *,
        latest_sa: typing.Optional[bool] = OMIT,
        num_db_connections: typing.Optional[int] = OMIT,
        num_auto_db_connections: typing.Optional[int] = OMIT,
        connection_pool_auto_size: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        db_username: typing.Optional[str] = OMIT,
        db_password: typing.Optional[str] = OMIT,
        db_url: typing.Optional[str] = OMIT,
        ssl_enabled: typing.Optional[bool] = OMIT,
        ssl_mode: typing.Optional[str] = OMIT,
        ssl_cert: typing.Optional[str] = OMIT,
        ssl_key: typing.Optional[str] = OMIT,
        ssl_root_cert: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        latest_sa : typing.Optional[bool]

        num_db_connections : typing.Optional[int]

        num_auto_db_connections : typing.Optional[int]

        connection_pool_auto_size : typing.Optional[bool]

        archive : typing.Optional[bool]

        db_username : typing.Optional[str]

        db_password : typing.Optional[str]

        db_url : typing.Optional[str]

        ssl_enabled : typing.Optional[bool]

        ssl_mode : typing.Optional[str]

        ssl_cert : typing.Optional[str]

        ssl_key : typing.Optional[str]

        ssl_root_cert : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/config",
            method="PUT",
            json={
                "latestSA": latest_sa,
                "numDbConnections": num_db_connections,
                "numAutoDbConnections": num_auto_db_connections,
                "connectionPoolAutoSize": connection_pool_auto_size,
                "archive": archive,
                "dbUsername": db_username,
                "dbPassword": db_password,
                "dbUrl": db_url,
                "sslEnabled": ssl_enabled,
                "sslMode": ssl_mode,
                "sslCert": ssl_cert,
                "sslKey": ssl_key,
                "sslRootCert": ssl_root_cert,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def get_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    async def modify_data_feed(
        self,
        name_: str,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name_ : str

        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name_)}",
            method="PUT",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
                "uuid": uuid_,
                "type": type,
                "tag": tag,
                "sync": sync,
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
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    async def delete_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    async def get_input_metrics(
        self,
        *,
        exclude_data_feeds: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSortedSetInputMetric]:
        """
        Parameters
        ----------
        exclude_data_feeds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSortedSetInputMetric]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs",
            method="GET",
            params={
                "excludeDataFeeds": exclude_data_feeds,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetInputMetric,
                    parse_obj_as(
                        type_=ApiResponseSortedSetInputMetric,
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

    async def create_input(
        self,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseInput]:
        """
        Parameters
        ----------
        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseInput]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs",
            method="POST",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInput,
                    parse_obj_as(
                        type_=ApiResponseInput,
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

    async def create_data_feed(
        self,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseDataFeed]:
        """
        Parameters
        ----------
        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds",
            method="POST",
            json={
                "filtergroup": filtergroup,
                "filter": convert_and_respect_annotation_metadata(object_=filter, annotation=Filter, direction="write"),
                "auth": auth,
                "authRequired": auth_required,
                "name": name,
                "protocol": protocol,
                "port": port,
                "group": group,
                "iface": iface,
                "archive": archive,
                "anongroup": anongroup,
                "archiveOnly": archive_only,
                "coreVersion": core_version,
                "syncCacheRetentionSeconds": sync_cache_retention_seconds,
                "maxMessageReadSizeBytes": max_message_read_size_bytes,
                "coreVersion2TlsVersions": core_version2tls_versions,
                "federated": federated,
                "binaryPayloadWebsocketOnly": binary_payload_websocket_only,
                "quicConnectionTimeoutSeconds": quic_connection_timeout_seconds,
                "uuid": uuid_,
                "type": type,
                "tag": tag,
                "sync": sync,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeed,
                    parse_obj_as(
                        type_=ApiResponseDataFeed,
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

    async def get_input_metric(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseInputMetric]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseInputMetric]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInputMetric,
                    parse_obj_as(
                        type_=ApiResponseInputMetric,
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

    async def deolete_input(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseInput]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseInput]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/inputs/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInput,
                    parse_obj_as(
                        type_=ApiResponseInput,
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

    async def is_store_forward_chat_enabled(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/inputs/storeForwardChat/enabled",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    async def get_database_cot_counts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMapStringInteger]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapStringInteger]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/database/cotCount",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapStringInteger,
                    parse_obj_as(
                        type_=ApiResponseMapStringInteger,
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
