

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
from ..types.create_node_response import CreateNodeResponse
from ..types.delete_node_response import DeleteNodeResponse
from ..types.get_node_response import GetNodeResponse
from ..types.http_generic_error import HttpGenericError
from ..types.http_validation_error import HttpValidationError
from ..types.node_config import NodeConfig
from ..types.node_network_config import NodeNetworkConfig
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_node(
        self,
        cluster_id_path_param: str,
        *,
        cluster_id: typing.Optional[str] = OMIT,
        budget_type: typing.Optional[str] = OMIT,
        node_networks: typing.Optional[typing.Dict[str, NodeNetworkConfig]] = OMIT,
        node_type: typing.Optional[str] = OMIT,
        node_config: typing.Optional[NodeConfig] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateNodeResponse]:
        """
        Creates node. Apply logic from cluster configuration.

        Parameters
        ----------
        cluster_id_path_param : str
            Cluster to which the new node will be attached

        cluster_id : typing.Optional[str]

        budget_type : typing.Optional[str]

        node_networks : typing.Optional[typing.Dict[str, NodeNetworkConfig]]


        node_type : typing.Optional[str]

        node_config : typing.Optional[NodeConfig]

        labels : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateNodeResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id_path_param)}/node",
            method="POST",
            json={
                "cluster_id": cluster_id,
                "budget_type": budget_type,
                "node_networks": convert_and_respect_annotation_metadata(
                    object_=node_networks, annotation=typing.Dict[str, NodeNetworkConfig], direction="write"
                ),
                "node_type": node_type,
                "node_config": convert_and_respect_annotation_metadata(
                    object_=node_config, annotation=typing.Optional[NodeConfig], direction="write"
                ),
                "labels": labels,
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
                    CreateNodeResponse,
                    parse_obj_as(
                        type_=CreateNodeResponse,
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

    def get_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetNodeResponse]:
        """
        Get details for a specific node.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetNodeResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}/node/{encode_path_param(node_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNodeResponse,
                    parse_obj_as(
                        type_=GetNodeResponse,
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

    def delete_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteNodeResponse]:
        """
        Delete a node from a cluster.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteNodeResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}/node/{encode_path_param(node_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteNodeResponse,
                    parse_obj_as(
                        type_=DeleteNodeResponse,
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


class AsyncRawNodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_node(
        self,
        cluster_id_path_param: str,
        *,
        cluster_id: typing.Optional[str] = OMIT,
        budget_type: typing.Optional[str] = OMIT,
        node_networks: typing.Optional[typing.Dict[str, NodeNetworkConfig]] = OMIT,
        node_type: typing.Optional[str] = OMIT,
        node_config: typing.Optional[NodeConfig] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateNodeResponse]:
        """
        Creates node. Apply logic from cluster configuration.

        Parameters
        ----------
        cluster_id_path_param : str
            Cluster to which the new node will be attached

        cluster_id : typing.Optional[str]

        budget_type : typing.Optional[str]

        node_networks : typing.Optional[typing.Dict[str, NodeNetworkConfig]]


        node_type : typing.Optional[str]

        node_config : typing.Optional[NodeConfig]

        labels : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateNodeResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id_path_param)}/node",
            method="POST",
            json={
                "cluster_id": cluster_id,
                "budget_type": budget_type,
                "node_networks": convert_and_respect_annotation_metadata(
                    object_=node_networks, annotation=typing.Dict[str, NodeNetworkConfig], direction="write"
                ),
                "node_type": node_type,
                "node_config": convert_and_respect_annotation_metadata(
                    object_=node_config, annotation=typing.Optional[NodeConfig], direction="write"
                ),
                "labels": labels,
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
                    CreateNodeResponse,
                    parse_obj_as(
                        type_=CreateNodeResponse,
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

    async def get_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetNodeResponse]:
        """
        Get details for a specific node.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetNodeResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}/node/{encode_path_param(node_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNodeResponse,
                    parse_obj_as(
                        type_=GetNodeResponse,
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

    async def delete_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteNodeResponse]:
        """
        Delete a node from a cluster.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteNodeResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"cluster/{encode_path_param(cluster_id)}/node/{encode_path_param(node_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteNodeResponse,
                    parse_obj_as(
                        type_=DeleteNodeResponse,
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
