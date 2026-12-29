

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
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.circuit_breaker_config import CircuitBreakerConfig
from ..types.cluster_config_load_balancer import ClusterConfigLoadBalancer
from ..types.cluster_config_type import ClusterConfigType
from ..types.cluster_info import ClusterInfo
from ..types.endpoint_config import EndpointConfig
from ..types.error_response import ErrorResponse
from ..types.health_check_config import HealthCheckConfig
from .types.list_cluster_endpoints_response import ListClusterEndpointsResponse
from .types.list_clusters_request_order import ListClustersRequestOrder
from .types.list_clusters_response import ListClustersResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[ListClustersRequestOrder] = None,
        name: typing.Optional[str] = None,
        healthy: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListClustersResponse]:
        """
        Returns a paginated list of configured clusters

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        sort : typing.Optional[str]
            Field to sort by

        order : typing.Optional[ListClustersRequestOrder]
            Sort order

        name : typing.Optional[str]
            Filter by cluster name (prefix match)

        healthy : typing.Optional[bool]
            Filter by health status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListClustersResponse]
            List of clusters
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/clusters",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "sort": sort,
                "order": order,
                "name": name,
                "healthy": healthy,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListClustersResponse,
                    parse_obj_as(
                        type_=ListClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def create_cluster(
        self,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Creates a new upstream cluster.

        Parameters
        ----------
        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ClusterInfo]
            Cluster created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/clusters",
            method="POST",
            json={
                "name": name,
                "type": type,
                "load_balancer": load_balancer,
                "connect_timeout": connect_timeout,
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[EndpointConfig], direction="write"
                ),
                "health_check": convert_and_respect_annotation_metadata(
                    object_=health_check, annotation=HealthCheckConfig, direction="write"
                ),
                "circuit_breaker": convert_and_respect_annotation_metadata(
                    object_=circuit_breaker, annotation=CircuitBreakerConfig, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def get_cluster(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Returns details of a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ClusterInfo]
            Cluster details
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def update_cluster(
        self,
        name_: str,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Updates an existing cluster configuration.

        Parameters
        ----------
        name_ : str
            Cluster name

        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ClusterInfo]
            Cluster updated
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name_)}",
            method="PUT",
            json={
                "name": name,
                "type": type,
                "load_balancer": load_balancer,
                "connect_timeout": connect_timeout,
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[EndpointConfig], direction="write"
                ),
                "health_check": convert_and_respect_annotation_metadata(
                    object_=health_check, annotation=HealthCheckConfig, direction="write"
                ),
                "circuit_breaker": convert_and_respect_annotation_metadata(
                    object_=circuit_breaker, annotation=CircuitBreakerConfig, direction="write"
                ),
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
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def delete_cluster(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        *(Planned — not yet implemented.)*
        Removes a cluster from the configuration.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}",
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def list_cluster_endpoints(
        self,
        name: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListClusterEndpointsResponse]:
        """
        *(Planned — not yet implemented.)*
        Returns the endpoints for a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListClusterEndpointsResponse]
            List of endpoints
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}/endpoints",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListClusterEndpointsResponse,
                    parse_obj_as(
                        type_=ListClusterEndpointsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawClustersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[ListClustersRequestOrder] = None,
        name: typing.Optional[str] = None,
        healthy: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListClustersResponse]:
        """
        Returns a paginated list of configured clusters

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        sort : typing.Optional[str]
            Field to sort by

        order : typing.Optional[ListClustersRequestOrder]
            Sort order

        name : typing.Optional[str]
            Filter by cluster name (prefix match)

        healthy : typing.Optional[bool]
            Filter by health status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListClustersResponse]
            List of clusters
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/clusters",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "sort": sort,
                "order": order,
                "name": name,
                "healthy": healthy,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListClustersResponse,
                    parse_obj_as(
                        type_=ListClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def create_cluster(
        self,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Creates a new upstream cluster.

        Parameters
        ----------
        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ClusterInfo]
            Cluster created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/clusters",
            method="POST",
            json={
                "name": name,
                "type": type,
                "load_balancer": load_balancer,
                "connect_timeout": connect_timeout,
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[EndpointConfig], direction="write"
                ),
                "health_check": convert_and_respect_annotation_metadata(
                    object_=health_check, annotation=HealthCheckConfig, direction="write"
                ),
                "circuit_breaker": convert_and_respect_annotation_metadata(
                    object_=circuit_breaker, annotation=CircuitBreakerConfig, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def get_cluster(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Returns details of a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ClusterInfo]
            Cluster details
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def update_cluster(
        self,
        name_: str,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ClusterInfo]:
        """
        *(Planned — not yet implemented.)*
        Updates an existing cluster configuration.

        Parameters
        ----------
        name_ : str
            Cluster name

        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ClusterInfo]
            Cluster updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name_)}",
            method="PUT",
            json={
                "name": name,
                "type": type,
                "load_balancer": load_balancer,
                "connect_timeout": connect_timeout,
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[EndpointConfig], direction="write"
                ),
                "health_check": convert_and_respect_annotation_metadata(
                    object_=health_check, annotation=HealthCheckConfig, direction="write"
                ),
                "circuit_breaker": convert_and_respect_annotation_metadata(
                    object_=circuit_breaker, annotation=CircuitBreakerConfig, direction="write"
                ),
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
                    ClusterInfo,
                    parse_obj_as(
                        type_=ClusterInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def delete_cluster(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        *(Planned — not yet implemented.)*
        Removes a cluster from the configuration.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}",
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def list_cluster_endpoints(
        self,
        name: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListClusterEndpointsResponse]:
        """
        *(Planned — not yet implemented.)*
        Returns the endpoints for a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListClusterEndpointsResponse]
            List of endpoints
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/clusters/{encode_path_param(name)}/endpoints",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListClusterEndpointsResponse,
                    parse_obj_as(
                        type_=ListClusterEndpointsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
