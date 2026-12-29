

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..errors.server_error import ServerError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_generic_error import HttpGenericError
from ..types.http_validation_error import HttpValidationError
from ..types.port_allocation_response import PortAllocationResponse
from ..types.port_config_response import PortConfigResponse
from ..types.port_release_response import PortReleaseResponse
from ..types.port_statistics import PortStatistics
from ..types.port_use_response import PortUseResponse
from ..types.ports_released_response import PortsReleasedResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPortsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_port_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortConfigResponse]:
        """
        Returns the current port allocation service configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortConfigResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortConfigResponse,
                    parse_obj_as(
                        type_=PortConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def allocate_port(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortAllocationResponse]:
        """
        Allocates a random available port in the configured range.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortAllocationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports/allocate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortAllocationResponse,
                    parse_obj_as(
                        type_=PortAllocationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def use_port(
        self,
        *,
        allocation_id: str,
        cluster_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortUseResponse]:
        """
        Assigns a previously allocated port to a specific cluster and node.

        Parameters
        ----------
        allocation_id : str

        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortUseResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports/use",
            method="POST",
            json={
                "allocation_id": allocation_id,
                "cluster_id": cluster_id,
                "node_id": node_id,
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
                    PortUseResponse,
                    parse_obj_as(
                        type_=PortUseResponse,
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

    def get_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortAllocationResponse]:
        """
        Returns details about a specific port allocation.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortAllocationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"ports/{encode_path_param(allocation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortAllocationResponse,
                    parse_obj_as(
                        type_=PortAllocationResponse,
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

    def cancel_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortReleaseResponse]:
        """
        Releases a port back to the available pool.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortReleaseResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"ports/{encode_path_param(allocation_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortReleaseResponse,
                    parse_obj_as(
                        type_=PortReleaseResponse,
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

    def list_port_allocations(
        self,
        *,
        status: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PortAllocationResponse]]:
        """
        Lists all port allocations with optional filtering.

        Parameters
        ----------
        status : typing.Optional[str]
            Filter by status (allocated or in_use)

        cluster_id : typing.Optional[str]
            Filter by cluster ID

        node_id : typing.Optional[str]
            Filter by node ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PortAllocationResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports",
            method="GET",
            params={
                "status": status,
                "cluster_id": cluster_id,
                "node_id": node_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PortAllocationResponse],
                    parse_obj_as(
                        type_=typing.List[PortAllocationResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def get_port_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortStatistics]:
        """
        Provides statistics about port allocation usage.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortStatistics]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortStatistics,
                    parse_obj_as(
                        type_=PortStatistics,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def release_ports_by_cluster_node(
        self,
        *,
        cluster_id: str,
        node_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortsReleasedResponse]:
        """
        Releases all ports associated with a cluster or node.

        Parameters
        ----------
        cluster_id : str

        node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortsReleasedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ports/release",
            method="DELETE",
            json={
                "cluster_id": cluster_id,
                "node_id": node_id,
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
                    PortsReleasedResponse,
                    parse_obj_as(
                        type_=PortsReleasedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawPortsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_port_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortConfigResponse]:
        """
        Returns the current port allocation service configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortConfigResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortConfigResponse,
                    parse_obj_as(
                        type_=PortConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def allocate_port(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortAllocationResponse]:
        """
        Allocates a random available port in the configured range.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortAllocationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports/allocate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortAllocationResponse,
                    parse_obj_as(
                        type_=PortAllocationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def use_port(
        self,
        *,
        allocation_id: str,
        cluster_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortUseResponse]:
        """
        Assigns a previously allocated port to a specific cluster and node.

        Parameters
        ----------
        allocation_id : str

        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortUseResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports/use",
            method="POST",
            json={
                "allocation_id": allocation_id,
                "cluster_id": cluster_id,
                "node_id": node_id,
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
                    PortUseResponse,
                    parse_obj_as(
                        type_=PortUseResponse,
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

    async def get_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortAllocationResponse]:
        """
        Returns details about a specific port allocation.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortAllocationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"ports/{encode_path_param(allocation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortAllocationResponse,
                    parse_obj_as(
                        type_=PortAllocationResponse,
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

    async def cancel_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortReleaseResponse]:
        """
        Releases a port back to the available pool.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortReleaseResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"ports/{encode_path_param(allocation_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortReleaseResponse,
                    parse_obj_as(
                        type_=PortReleaseResponse,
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

    async def list_port_allocations(
        self,
        *,
        status: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PortAllocationResponse]]:
        """
        Lists all port allocations with optional filtering.

        Parameters
        ----------
        status : typing.Optional[str]
            Filter by status (allocated or in_use)

        cluster_id : typing.Optional[str]
            Filter by cluster ID

        node_id : typing.Optional[str]
            Filter by node ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PortAllocationResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports",
            method="GET",
            params={
                "status": status,
                "cluster_id": cluster_id,
                "node_id": node_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PortAllocationResponse],
                    parse_obj_as(
                        type_=typing.List[PortAllocationResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def get_port_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortStatistics]:
        """
        Provides statistics about port allocation usage.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortStatistics]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortStatistics,
                    parse_obj_as(
                        type_=PortStatistics,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def release_ports_by_cluster_node(
        self,
        *,
        cluster_id: str,
        node_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortsReleasedResponse]:
        """
        Releases all ports associated with a cluster or node.

        Parameters
        ----------
        cluster_id : str

        node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortsReleasedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ports/release",
            method="DELETE",
            json={
                "cluster_id": cluster_id,
                "node_id": node_id,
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
                    PortsReleasedResponse,
                    parse_obj_as(
                        type_=PortsReleasedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
