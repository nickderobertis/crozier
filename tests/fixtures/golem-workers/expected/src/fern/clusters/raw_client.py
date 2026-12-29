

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
from ..errors.not_found_error import NotFoundError
from ..errors.server_error import ServerError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.allocation_config import AllocationConfig
from ..types.budget_config import BudgetConfig
from ..types.create_cluster_response import CreateClusterResponse
from ..types.delete_cluster_response import DeleteClusterResponse
from ..types.get_cluster_response import GetClusterResponse
from ..types.http_generic_error import HttpGenericError
from ..types.http_validation_error import HttpValidationError
from ..types.network_config import NetworkConfig
from ..types.node_config import NodeConfig
from ..types.payment_config import PaymentConfig
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_clusters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Lists available clusters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "cluster",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    def create_cluster(
        self,
        *,
        budget_types: typing.Dict[str, BudgetConfig],
        cluster_id: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_config: typing.Optional[PaymentConfig] = OMIT,
        allocation_config: typing.Optional[AllocationConfig] = OMIT,
        network_types: typing.Optional[typing.Dict[str, NetworkConfig]] = OMIT,
        node_types: typing.Optional[typing.Dict[str, NodeConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateClusterResponse]:
        """
        Creates cluster and schedules its start.

        Parameters
        ----------
        budget_types : typing.Dict[str, BudgetConfig]
            Collection of Budget configurations that nodes can reference by the key.

        cluster_id : typing.Optional[str]

        labels : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata labels for the cluster in key-value format.

        payment_config : typing.Optional[PaymentConfig]
            Payment configuration that will be applied on the whole cluster. Can be replaced by `payment_config` in `budget_types`.

        allocation_config : typing.Optional[AllocationConfig]
            Allocation configuration that will be applied on the whole cluster. Can be replaced by `allocation_config` in `budget_types`.

        network_types : typing.Optional[typing.Dict[str, NetworkConfig]]
            Collection of Network configurations that nodes can reference by the key.

        node_types : typing.Optional[typing.Dict[str, NodeConfig]]
            Collection of Node configurations that nodes can reference by the key. Can be extended by the node.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateClusterResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "cluster",
            method="POST",
            json={
                "cluster_id": cluster_id,
                "labels": labels,
                "payment_config": convert_and_respect_annotation_metadata(
                    object_=payment_config, annotation=PaymentConfig, direction="write"
                ),
                "allocation_config": convert_and_respect_annotation_metadata(
                    object_=allocation_config, annotation=typing.Optional[AllocationConfig], direction="write"
                ),
                "budget_types": convert_and_respect_annotation_metadata(
                    object_=budget_types, annotation=typing.Dict[str, BudgetConfig], direction="write"
                ),
                "network_types": convert_and_respect_annotation_metadata(
                    object_=network_types, annotation=typing.Dict[str, NetworkConfig], direction="write"
                ),
                "node_types": convert_and_respect_annotation_metadata(
                    object_=node_types, annotation=typing.Dict[str, NodeConfig], direction="write"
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
                    CreateClusterResponse,
                    parse_obj_as(
                        type_=CreateClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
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
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClusterResponse]:
        """
        Get details for a specific cluster.

        Parameters
        ----------
        cluster_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClusterResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClusterResponse,
                    parse_obj_as(
                        type_=GetClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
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
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteClusterResponse]:
        """
        Delete a cluster.

        Parameters
        ----------
        cluster_id : str
            cluster identifier given in create-cluster operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteClusterResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClusterResponse,
                    parse_obj_as(
                        type_=DeleteClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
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
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Lists available clusters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "cluster",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    async def create_cluster(
        self,
        *,
        budget_types: typing.Dict[str, BudgetConfig],
        cluster_id: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_config: typing.Optional[PaymentConfig] = OMIT,
        allocation_config: typing.Optional[AllocationConfig] = OMIT,
        network_types: typing.Optional[typing.Dict[str, NetworkConfig]] = OMIT,
        node_types: typing.Optional[typing.Dict[str, NodeConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateClusterResponse]:
        """
        Creates cluster and schedules its start.

        Parameters
        ----------
        budget_types : typing.Dict[str, BudgetConfig]
            Collection of Budget configurations that nodes can reference by the key.

        cluster_id : typing.Optional[str]

        labels : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata labels for the cluster in key-value format.

        payment_config : typing.Optional[PaymentConfig]
            Payment configuration that will be applied on the whole cluster. Can be replaced by `payment_config` in `budget_types`.

        allocation_config : typing.Optional[AllocationConfig]
            Allocation configuration that will be applied on the whole cluster. Can be replaced by `allocation_config` in `budget_types`.

        network_types : typing.Optional[typing.Dict[str, NetworkConfig]]
            Collection of Network configurations that nodes can reference by the key.

        node_types : typing.Optional[typing.Dict[str, NodeConfig]]
            Collection of Node configurations that nodes can reference by the key. Can be extended by the node.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateClusterResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "cluster",
            method="POST",
            json={
                "cluster_id": cluster_id,
                "labels": labels,
                "payment_config": convert_and_respect_annotation_metadata(
                    object_=payment_config, annotation=PaymentConfig, direction="write"
                ),
                "allocation_config": convert_and_respect_annotation_metadata(
                    object_=allocation_config, annotation=typing.Optional[AllocationConfig], direction="write"
                ),
                "budget_types": convert_and_respect_annotation_metadata(
                    object_=budget_types, annotation=typing.Dict[str, BudgetConfig], direction="write"
                ),
                "network_types": convert_and_respect_annotation_metadata(
                    object_=network_types, annotation=typing.Dict[str, NetworkConfig], direction="write"
                ),
                "node_types": convert_and_respect_annotation_metadata(
                    object_=node_types, annotation=typing.Dict[str, NodeConfig], direction="write"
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
                    CreateClusterResponse,
                    parse_obj_as(
                        type_=CreateClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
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
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClusterResponse]:
        """
        Get details for a specific cluster.

        Parameters
        ----------
        cluster_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClusterResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClusterResponse,
                    parse_obj_as(
                        type_=GetClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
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
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteClusterResponse]:
        """
        Delete a cluster.

        Parameters
        ----------
        cluster_id : str
            cluster identifier given in create-cluster operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteClusterResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClusterResponse,
                    parse_obj_as(
                        type_=DeleteClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpGenericError,
                        parse_obj_as(
                            type_=HttpGenericError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
