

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.error import Error
from ..types.latest_topology_snapshot import LatestTopologySnapshot
from ..types.network_graph import NetworkGraph
from ..types.topology_observation import TopologyObservation
from .types.get_topologies_by_id_observations_response_item import GetTopologiesByIdObservationsResponseItem
from .types.post_topologies_by_topology_id_sources_by_source_id_observation_request_status import (
    PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus,
)
from .types.post_topologies_by_topology_id_sources_by_source_id_observation_response import (
    PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTopologyObservationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_topologies_by_id_observations(
        self, id: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetTopologiesByIdObservationsResponseItem]]:
        """
        Parameters
        ----------
        id : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetTopologiesByIdObservationsResponseItem]]
            Observation summaries
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/observations",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetTopologiesByIdObservationsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetTopologiesByIdObservationsResponseItem],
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

    def get_topologies_by_id_observations_by_obs_id(
        self, id: str, obs_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TopologyObservation]:
        """
        Parameters
        ----------
        id : str

        obs_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TopologyObservation]
            Observation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/observations/{encode_path_param(obs_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TopologyObservation,
                    parse_obj_as(
                        type_=TopologyObservation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LatestTopologySnapshot]:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LatestTopologySnapshot]
            Latest snapshot
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(topology_id)}/sources/{encode_path_param(source_id)}/latest-snapshot",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LatestTopologySnapshot,
                    parse_obj_as(
                        type_=LatestTopologySnapshot,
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

    def post_topologies_by_topology_id_sources_by_source_id_observation(
        self,
        topology_id: str,
        source_id: str,
        *,
        graph: NetworkGraph,
        status: typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse]:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        graph : NetworkGraph

        status : typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse]
            Recorded observation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(topology_id)}/sources/{encode_path_param(source_id)}/observation",
            method="POST",
            json={
                "graph": convert_and_respect_annotation_metadata(
                    object_=graph, annotation=NetworkGraph, direction="write"
                ),
                "status": status,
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
                    PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
                    parse_obj_as(
                        type_=PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawTopologyObservationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_topologies_by_id_observations(
        self, id: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetTopologiesByIdObservationsResponseItem]]:
        """
        Parameters
        ----------
        id : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetTopologiesByIdObservationsResponseItem]]
            Observation summaries
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/observations",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetTopologiesByIdObservationsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetTopologiesByIdObservationsResponseItem],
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

    async def get_topologies_by_id_observations_by_obs_id(
        self, id: str, obs_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TopologyObservation]:
        """
        Parameters
        ----------
        id : str

        obs_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TopologyObservation]
            Observation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/observations/{encode_path_param(obs_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TopologyObservation,
                    parse_obj_as(
                        type_=TopologyObservation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LatestTopologySnapshot]:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LatestTopologySnapshot]
            Latest snapshot
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(topology_id)}/sources/{encode_path_param(source_id)}/latest-snapshot",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LatestTopologySnapshot,
                    parse_obj_as(
                        type_=LatestTopologySnapshot,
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

    async def post_topologies_by_topology_id_sources_by_source_id_observation(
        self,
        topology_id: str,
        source_id: str,
        *,
        graph: NetworkGraph,
        status: typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse]:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        graph : NetworkGraph

        status : typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse]
            Recorded observation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(topology_id)}/sources/{encode_path_param(source_id)}/observation",
            method="POST",
            json={
                "graph": convert_and_respect_annotation_metadata(
                    object_=graph, annotation=NetworkGraph, direction="write"
                ),
                "status": status,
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
                    PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
                    parse_obj_as(
                        type_=PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
