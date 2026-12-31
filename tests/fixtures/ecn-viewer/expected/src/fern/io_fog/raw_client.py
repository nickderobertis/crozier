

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
from ..errors.unauthorized_error import UnauthorizedError
from ..types.hal_info import HalInfo
from ..types.io_fog_node_info_response import IoFogNodeInfoResponse
from ..types.io_fog_nodes_list_response import IoFogNodesListResponse
from ..types.new_io_fog_node_response import NewIoFogNodeResponse
from ..types.provisioning_key_response import ProvisioningKeyResponse
from ..types.update_io_fog_node_request_body_nats_mode import UpdateIoFogNodeRequestBodyNatsMode
from ..types.update_io_fog_node_request_body_router_mode import UpdateIoFogNodeRequestBodyRouterMode
from .types.set_version_command_request_version_command import SetVersionCommandRequestVersionCommand
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawIoFogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_io_fog_nodes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IoFogNodesListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IoFogNodesListResponse]
            List of ioFog nodes
        """
        _response = self._client_wrapper.httpx_client.request(
            "iofog-list",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IoFogNodesListResponse,
                    parse_obj_as(
                        type_=IoFogNodesListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def create_io_fog_node(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NewIoFogNodeResponse]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NewIoFogNodeResponse]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "iofog",
            method="POST",
            json={
                "name": name,
                "location": location,
                "latitude": latitude,
                "longitude": longitude,
                "description": description,
                "dockerUrl": docker_url,
                "containerEngine": container_engine,
                "deploymentType": deployment_type,
                "diskLimit": disk_limit,
                "diskDirectory": disk_directory,
                "memoryLimit": memory_limit,
                "cpuLimit": cpu_limit,
                "logLimit": log_limit,
                "logDirectory": log_directory,
                "logFileCount": log_file_count,
                "statusFrequency": status_frequency,
                "changeFrequency": change_frequency,
                "deviceScanFrequency": device_scan_frequency,
                "bluetoothEnabled": bluetooth_enabled,
                "watchdogEnabled": watchdog_enabled,
                "abstractedHardwareEnabled": abstracted_hardware_enabled,
                "fogType": fog_type,
                "dockerPruningFrequency": docker_pruning_frequency,
                "availableDiskThreshold": available_disk_threshold,
                "logLevel": log_level,
                "isSystem": is_system,
                "routerMode": router_mode,
                "messagingPort": messaging_port,
                "interRouterPort": inter_router_port,
                "edgeRouterPort": edge_router_port,
                "natsMode": nats_mode,
                "natsServerPort": nats_server_port,
                "natsLeafPort": nats_leaf_port,
                "natsClusterPort": nats_cluster_port,
                "natsMqttPort": nats_mqtt_port,
                "natsHttpPort": nats_http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
                "upstreamNatsServers": upstream_nats_servers,
                "host": host,
                "tags": tags,
                "upstreamRouters": upstream_routers,
                "networkRouter": network_router,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewIoFogNodeResponse,
                    parse_obj_as(
                        type_=NewIoFogNodeResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IoFogNodeInfoResponse]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IoFogNodeInfoResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IoFogNodeInfoResponse,
                    parse_obj_as(
                        type_=IoFogNodeInfoResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def delete_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update_io_fog_node(
        self,
        uuid_: str,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
            method="PATCH",
            json={
                "name": name,
                "location": location,
                "latitude": latitude,
                "longitude": longitude,
                "description": description,
                "dockerUrl": docker_url,
                "containerEngine": container_engine,
                "deploymentType": deployment_type,
                "diskLimit": disk_limit,
                "diskDirectory": disk_directory,
                "memoryLimit": memory_limit,
                "cpuLimit": cpu_limit,
                "logLimit": log_limit,
                "logDirectory": log_directory,
                "logFileCount": log_file_count,
                "statusFrequency": status_frequency,
                "changeFrequency": change_frequency,
                "deviceScanFrequency": device_scan_frequency,
                "bluetoothEnabled": bluetooth_enabled,
                "watchdogEnabled": watchdog_enabled,
                "abstractedHardwareEnabled": abstracted_hardware_enabled,
                "fogType": fog_type,
                "dockerPruningFrequency": docker_pruning_frequency,
                "availableDiskThreshold": available_disk_threshold,
                "logLevel": log_level,
                "isSystem": is_system,
                "routerMode": router_mode,
                "messagingPort": messaging_port,
                "interRouterPort": inter_router_port,
                "edgeRouterPort": edge_router_port,
                "natsMode": nats_mode,
                "natsServerPort": nats_server_port,
                "natsLeafPort": nats_leaf_port,
                "natsClusterPort": nats_cluster_port,
                "natsMqttPort": nats_mqtt_port,
                "natsHttpPort": nats_http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
                "upstreamNatsServers": upstream_nats_servers,
                "host": host,
                "tags": tags,
                "upstreamRouters": upstream_routers,
                "networkRouter": network_router,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def generate_provisioning_key(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProvisioningKeyResponse]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProvisioningKeyResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/provisioning-key",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProvisioningKeyResponse,
                    parse_obj_as(
                        type_=ProvisioningKeyResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_version_command(
        self,
        uuid_: str,
        version_command: SetVersionCommandRequestVersionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        version_command : SetVersionCommandRequestVersionCommand
            change version command

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/version/{encode_path_param(version_command)}",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_reboot_command(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/reboot",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_prune_command(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/prune",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_fog_hal_hardware_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HalInfo]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HalInfo]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/hal/hw",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HalInfo,
                    parse_obj_as(
                        type_=HalInfo,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_fog_hal_usb_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HalInfo]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HalInfo]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/hal/usb",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HalInfo,
                    parse_obj_as(
                        type_=HalInfo,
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawIoFogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_io_fog_nodes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IoFogNodesListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IoFogNodesListResponse]
            List of ioFog nodes
        """
        _response = await self._client_wrapper.httpx_client.request(
            "iofog-list",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IoFogNodesListResponse,
                    parse_obj_as(
                        type_=IoFogNodesListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def create_io_fog_node(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NewIoFogNodeResponse]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NewIoFogNodeResponse]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "iofog",
            method="POST",
            json={
                "name": name,
                "location": location,
                "latitude": latitude,
                "longitude": longitude,
                "description": description,
                "dockerUrl": docker_url,
                "containerEngine": container_engine,
                "deploymentType": deployment_type,
                "diskLimit": disk_limit,
                "diskDirectory": disk_directory,
                "memoryLimit": memory_limit,
                "cpuLimit": cpu_limit,
                "logLimit": log_limit,
                "logDirectory": log_directory,
                "logFileCount": log_file_count,
                "statusFrequency": status_frequency,
                "changeFrequency": change_frequency,
                "deviceScanFrequency": device_scan_frequency,
                "bluetoothEnabled": bluetooth_enabled,
                "watchdogEnabled": watchdog_enabled,
                "abstractedHardwareEnabled": abstracted_hardware_enabled,
                "fogType": fog_type,
                "dockerPruningFrequency": docker_pruning_frequency,
                "availableDiskThreshold": available_disk_threshold,
                "logLevel": log_level,
                "isSystem": is_system,
                "routerMode": router_mode,
                "messagingPort": messaging_port,
                "interRouterPort": inter_router_port,
                "edgeRouterPort": edge_router_port,
                "natsMode": nats_mode,
                "natsServerPort": nats_server_port,
                "natsLeafPort": nats_leaf_port,
                "natsClusterPort": nats_cluster_port,
                "natsMqttPort": nats_mqtt_port,
                "natsHttpPort": nats_http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
                "upstreamNatsServers": upstream_nats_servers,
                "host": host,
                "tags": tags,
                "upstreamRouters": upstream_routers,
                "networkRouter": network_router,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewIoFogNodeResponse,
                    parse_obj_as(
                        type_=NewIoFogNodeResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IoFogNodeInfoResponse]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IoFogNodeInfoResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IoFogNodeInfoResponse,
                    parse_obj_as(
                        type_=IoFogNodeInfoResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def delete_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update_io_fog_node(
        self,
        uuid_: str,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}",
            method="PATCH",
            json={
                "name": name,
                "location": location,
                "latitude": latitude,
                "longitude": longitude,
                "description": description,
                "dockerUrl": docker_url,
                "containerEngine": container_engine,
                "deploymentType": deployment_type,
                "diskLimit": disk_limit,
                "diskDirectory": disk_directory,
                "memoryLimit": memory_limit,
                "cpuLimit": cpu_limit,
                "logLimit": log_limit,
                "logDirectory": log_directory,
                "logFileCount": log_file_count,
                "statusFrequency": status_frequency,
                "changeFrequency": change_frequency,
                "deviceScanFrequency": device_scan_frequency,
                "bluetoothEnabled": bluetooth_enabled,
                "watchdogEnabled": watchdog_enabled,
                "abstractedHardwareEnabled": abstracted_hardware_enabled,
                "fogType": fog_type,
                "dockerPruningFrequency": docker_pruning_frequency,
                "availableDiskThreshold": available_disk_threshold,
                "logLevel": log_level,
                "isSystem": is_system,
                "routerMode": router_mode,
                "messagingPort": messaging_port,
                "interRouterPort": inter_router_port,
                "edgeRouterPort": edge_router_port,
                "natsMode": nats_mode,
                "natsServerPort": nats_server_port,
                "natsLeafPort": nats_leaf_port,
                "natsClusterPort": nats_cluster_port,
                "natsMqttPort": nats_mqtt_port,
                "natsHttpPort": nats_http_port,
                "jsStorageSize": js_storage_size,
                "jsMemoryStoreSize": js_memory_store_size,
                "upstreamNatsServers": upstream_nats_servers,
                "host": host,
                "tags": tags,
                "upstreamRouters": upstream_routers,
                "networkRouter": network_router,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def generate_provisioning_key(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProvisioningKeyResponse]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProvisioningKeyResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/provisioning-key",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProvisioningKeyResponse,
                    parse_obj_as(
                        type_=ProvisioningKeyResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_version_command(
        self,
        uuid_: str,
        version_command: SetVersionCommandRequestVersionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        version_command : SetVersionCommandRequestVersionCommand
            change version command

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/version/{encode_path_param(version_command)}",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_reboot_command(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/reboot",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_prune_command(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/prune",
            method="POST",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_fog_hal_hardware_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HalInfo]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HalInfo]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/hal/hw",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HalInfo,
                    parse_obj_as(
                        type_=HalInfo,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_fog_hal_usb_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HalInfo]:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HalInfo]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"iofog/{encode_path_param(uuid_)}/hal/usb",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HalInfo,
                    parse_obj_as(
                        type_=HalInfo,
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
            if _response.status_code == 500:
                raise InternalServerError(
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
