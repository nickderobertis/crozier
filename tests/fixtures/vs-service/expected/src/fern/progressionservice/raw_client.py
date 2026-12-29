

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
from ..types.progression_v1list_presets_response import ProgressionV1ListPresetsResponse
from ..types.progression_v1list_trees_response import ProgressionV1ListTreesResponse
from ..types.progression_v1talent_edge import ProgressionV1TalentEdge
from ..types.progression_v1talent_node import ProgressionV1TalentNode
from ..types.progression_v1talent_preset import ProgressionV1TalentPreset
from ..types.progression_v1talent_progress import ProgressionV1TalentProgress
from ..types.progression_v1talent_tree import ProgressionV1TalentTree
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProgressionserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getpointprogress(
        self, point_id: str, side: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1TalentProgress]:
        """
        Get a point's progression for a specific side (east/west).

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id : str

        side : str

        tree_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/points/{encode_path_param(point_id)}/sides/{encode_path_param(side)}/trees/{encode_path_param(tree_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    def purchasepointnode(
        self,
        point_id_path_param: str,
        side: str,
        tree_id_path_param: str,
        node_id_path_param: str,
        *,
        point_id: str,
        tree_id: str,
        node_id: str,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentProgress]:
        """
        Purchase a node in a key point's talent tree.
         Caller must be the leader of the settlement that controls the point.

         Errors:
           - NOT_FOUND (404): point, tree, or node not found
           - INVALID_ARGUMENT (400): node already purchased or parent not purchased
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller's settlement does not control this point
           - FAILED_PRECONDITION (412): insufficient imperial favor
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        side : str

        tree_id_path_param : str

        node_id_path_param : str

        point_id : str

        tree_id : str

        node_id : str

        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/points/{encode_path_param(point_id_path_param)}/sides/{encode_path_param(side)}/trees/{encode_path_param(tree_id_path_param)}/nodes/{encode_path_param(node_id_path_param)}:purchase",
            method="POST",
            json={
                "point_id": point_id,
                "tree_id": tree_id,
                "node_id": node_id,
                "settlement_id": settlement_id,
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
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    def listpresets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1ListPresetsResponse]:
        """
        List all presets.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1ListPresetsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/progression/presets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1ListPresetsResponse,
                    parse_obj_as(
                        type_=ProgressionV1ListPresetsResponse,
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

    def createpreset(
        self,
        *,
        name: str,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentPreset]:
        """
        Create a settlement preset (a named collection of tree IDs available to settlements).
         Requires progression:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        tree_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/progression/presets",
            method="POST",
            json={
                "name": name,
                "tree_ids": tree_ids,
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
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    def getpreset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1TalentPreset]:
        """
        Get a preset by ID.

         Errors:
           - NOT_FOUND (404): preset not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/presets/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    def updatepreset(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentPreset]:
        """
        Update a settlement preset. Requires progression:write scope.

         Errors:
           - NOT_FOUND (404): preset not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        tree_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/presets/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "tree_ids": tree_ids,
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
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    def getsettlementprogress(
        self, settlement_id: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1TalentProgress]:
        """
        Get a settlement's progress on a specific tree.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        tree_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/settlements/{encode_path_param(settlement_id)}/trees/{encode_path_param(tree_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    def purchasesettlementnode(
        self,
        settlement_id_path_param: str,
        tree_id_path_param: str,
        node_id_path_param: str,
        *,
        settlement_id: str,
        tree_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentProgress]:
        """
        Purchase a node in a settlement's talent tree.
         Caller must be the leader of settlement_id.

         Errors:
           - NOT_FOUND (404): tree or node not found
           - INVALID_ARGUMENT (400): node already purchased or parent not purchased
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is not the leader of the settlement
           - FAILED_PRECONDITION (412): insufficient imperial favor
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        tree_id_path_param : str

        node_id_path_param : str

        settlement_id : str

        tree_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/settlements/{encode_path_param(settlement_id_path_param)}/trees/{encode_path_param(tree_id_path_param)}/nodes/{encode_path_param(node_id_path_param)}:purchase",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "tree_id": tree_id,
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
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    def listtrees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1ListTreesResponse]:
        """
        List all talent trees.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1ListTreesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/progression/trees",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1ListTreesResponse,
                    parse_obj_as(
                        type_=ProgressionV1ListTreesResponse,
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

    def createtree(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentTree]:
        """
        Create a new talent tree template. Requires progression:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        nodes : typing.Optional[typing.Sequence[ProgressionV1TalentNode]]

        edges : typing.Optional[typing.Sequence[ProgressionV1TalentEdge]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/progression/trees",
            method="POST",
            json={
                "name": name,
                "description": description,
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[ProgressionV1TalentNode], direction="write"
                ),
                "edges": convert_and_respect_annotation_metadata(
                    object_=edges, annotation=typing.Sequence[ProgressionV1TalentEdge], direction="write"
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
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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

    def gettree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProgressionV1TalentTree]:
        """
        Get a talent tree by ID.

         Errors:
           - NOT_FOUND (404): tree not found
           - INVALID_ARGUMENT (400): invalid id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/trees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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

    def updatetree(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProgressionV1TalentTree]:
        """
        Update an existing talent tree template. Requires progression:write scope.

         Errors:
           - NOT_FOUND (404): tree not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        nodes : typing.Optional[typing.Sequence[ProgressionV1TalentNode]]

        edges : typing.Optional[typing.Sequence[ProgressionV1TalentEdge]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/progression/trees/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[ProgressionV1TalentNode], direction="write"
                ),
                "edges": convert_and_respect_annotation_metadata(
                    object_=edges, annotation=typing.Sequence[ProgressionV1TalentEdge], direction="write"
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
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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


class AsyncRawProgressionserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getpointprogress(
        self, point_id: str, side: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1TalentProgress]:
        """
        Get a point's progression for a specific side (east/west).

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id : str

        side : str

        tree_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/points/{encode_path_param(point_id)}/sides/{encode_path_param(side)}/trees/{encode_path_param(tree_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    async def purchasepointnode(
        self,
        point_id_path_param: str,
        side: str,
        tree_id_path_param: str,
        node_id_path_param: str,
        *,
        point_id: str,
        tree_id: str,
        node_id: str,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentProgress]:
        """
        Purchase a node in a key point's talent tree.
         Caller must be the leader of the settlement that controls the point.

         Errors:
           - NOT_FOUND (404): point, tree, or node not found
           - INVALID_ARGUMENT (400): node already purchased or parent not purchased
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller's settlement does not control this point
           - FAILED_PRECONDITION (412): insufficient imperial favor
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        side : str

        tree_id_path_param : str

        node_id_path_param : str

        point_id : str

        tree_id : str

        node_id : str

        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/points/{encode_path_param(point_id_path_param)}/sides/{encode_path_param(side)}/trees/{encode_path_param(tree_id_path_param)}/nodes/{encode_path_param(node_id_path_param)}:purchase",
            method="POST",
            json={
                "point_id": point_id,
                "tree_id": tree_id,
                "node_id": node_id,
                "settlement_id": settlement_id,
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
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    async def listpresets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1ListPresetsResponse]:
        """
        List all presets.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1ListPresetsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/progression/presets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1ListPresetsResponse,
                    parse_obj_as(
                        type_=ProgressionV1ListPresetsResponse,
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

    async def createpreset(
        self,
        *,
        name: str,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentPreset]:
        """
        Create a settlement preset (a named collection of tree IDs available to settlements).
         Requires progression:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        tree_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/progression/presets",
            method="POST",
            json={
                "name": name,
                "tree_ids": tree_ids,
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
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    async def getpreset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1TalentPreset]:
        """
        Get a preset by ID.

         Errors:
           - NOT_FOUND (404): preset not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/presets/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    async def updatepreset(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentPreset]:
        """
        Update a settlement preset. Requires progression:write scope.

         Errors:
           - NOT_FOUND (404): preset not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        tree_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentPreset]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/presets/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "tree_ids": tree_ids,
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
                    ProgressionV1TalentPreset,
                    parse_obj_as(
                        type_=ProgressionV1TalentPreset,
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

    async def getsettlementprogress(
        self, settlement_id: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1TalentProgress]:
        """
        Get a settlement's progress on a specific tree.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        tree_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/settlements/{encode_path_param(settlement_id)}/trees/{encode_path_param(tree_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    async def purchasesettlementnode(
        self,
        settlement_id_path_param: str,
        tree_id_path_param: str,
        node_id_path_param: str,
        *,
        settlement_id: str,
        tree_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentProgress]:
        """
        Purchase a node in a settlement's talent tree.
         Caller must be the leader of settlement_id.

         Errors:
           - NOT_FOUND (404): tree or node not found
           - INVALID_ARGUMENT (400): node already purchased or parent not purchased
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is not the leader of the settlement
           - FAILED_PRECONDITION (412): insufficient imperial favor
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        tree_id_path_param : str

        node_id_path_param : str

        settlement_id : str

        tree_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentProgress]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/settlements/{encode_path_param(settlement_id_path_param)}/trees/{encode_path_param(tree_id_path_param)}/nodes/{encode_path_param(node_id_path_param)}:purchase",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "tree_id": tree_id,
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
                    ProgressionV1TalentProgress,
                    parse_obj_as(
                        type_=ProgressionV1TalentProgress,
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

    async def listtrees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1ListTreesResponse]:
        """
        List all talent trees.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1ListTreesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/progression/trees",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1ListTreesResponse,
                    parse_obj_as(
                        type_=ProgressionV1ListTreesResponse,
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

    async def createtree(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentTree]:
        """
        Create a new talent tree template. Requires progression:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        nodes : typing.Optional[typing.Sequence[ProgressionV1TalentNode]]

        edges : typing.Optional[typing.Sequence[ProgressionV1TalentEdge]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/progression/trees",
            method="POST",
            json={
                "name": name,
                "description": description,
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[ProgressionV1TalentNode], direction="write"
                ),
                "edges": convert_and_respect_annotation_metadata(
                    object_=edges, annotation=typing.Sequence[ProgressionV1TalentEdge], direction="write"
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
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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

    async def gettree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProgressionV1TalentTree]:
        """
        Get a talent tree by ID.

         Errors:
           - NOT_FOUND (404): tree not found
           - INVALID_ARGUMENT (400): invalid id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/trees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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

    async def updatetree(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProgressionV1TalentTree]:
        """
        Update an existing talent tree template. Requires progression:write scope.

         Errors:
           - NOT_FOUND (404): tree not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires progression:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        nodes : typing.Optional[typing.Sequence[ProgressionV1TalentNode]]

        edges : typing.Optional[typing.Sequence[ProgressionV1TalentEdge]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProgressionV1TalentTree]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/progression/trees/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[ProgressionV1TalentNode], direction="write"
                ),
                "edges": convert_and_respect_annotation_metadata(
                    object_=edges, annotation=typing.Sequence[ProgressionV1TalentEdge], direction="write"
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
                    ProgressionV1TalentTree,
                    parse_obj_as(
                        type_=ProgressionV1TalentTree,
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
