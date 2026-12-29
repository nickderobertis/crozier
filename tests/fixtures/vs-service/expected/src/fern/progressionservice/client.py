

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.progression_v1list_presets_response import ProgressionV1ListPresetsResponse
from ..types.progression_v1list_trees_response import ProgressionV1ListTreesResponse
from ..types.progression_v1talent_edge import ProgressionV1TalentEdge
from ..types.progression_v1talent_node import ProgressionV1TalentNode
from ..types.progression_v1talent_preset import ProgressionV1TalentPreset
from ..types.progression_v1talent_progress import ProgressionV1TalentProgress
from ..types.progression_v1talent_tree import ProgressionV1TalentTree
from .raw_client import AsyncRawProgressionserviceClient, RawProgressionserviceClient


OMIT = typing.cast(typing.Any, ...)


class ProgressionserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgressionserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgressionserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgressionserviceClient
        """
        return self._raw_client

    def getpointprogress(
        self, point_id: str, side: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.getpointprogress(
            point_id="point_id",
            side="side",
            tree_id="tree_id",
        )
        """
        _response = self._raw_client.getpointprogress(point_id, side, tree_id, request_options=request_options)
        return _response.data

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
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.purchasepointnode(
            point_id_path_param="point_id",
            side="side",
            tree_id_path_param="tree_id",
            node_id_path_param="node_id",
            point_id="point_id",
            tree_id="tree_id",
            node_id="node_id",
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.purchasepointnode(
            point_id_path_param,
            side,
            tree_id_path_param,
            node_id_path_param,
            point_id=point_id,
            tree_id=tree_id,
            node_id=node_id,
            settlement_id=settlement_id,
            request_options=request_options,
        )
        return _response.data

    def listpresets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1ListPresetsResponse:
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
        ProgressionV1ListPresetsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.listpresets()
        """
        _response = self._raw_client.listpresets(request_options=request_options)
        return _response.data

    def createpreset(
        self,
        *,
        name: str,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.createpreset(
            name="name",
        )
        """
        _response = self._raw_client.createpreset(name=name, tree_ids=tree_ids, request_options=request_options)
        return _response.data

    def getpreset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.getpreset(
            id="id",
        )
        """
        _response = self._raw_client.getpreset(id, request_options=request_options)
        return _response.data

    def updatepreset(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.updatepreset(
            id="id",
        )
        """
        _response = self._raw_client.updatepreset(id, name=name, tree_ids=tree_ids, request_options=request_options)
        return _response.data

    def getsettlementprogress(
        self, settlement_id: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.getsettlementprogress(
            settlement_id="settlement_id",
            tree_id="tree_id",
        )
        """
        _response = self._raw_client.getsettlementprogress(settlement_id, tree_id, request_options=request_options)
        return _response.data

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
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.purchasesettlementnode(
            settlement_id_path_param="settlement_id",
            tree_id_path_param="tree_id",
            node_id_path_param="node_id",
            settlement_id="settlement_id",
            tree_id="tree_id",
            node_id="node_id",
        )
        """
        _response = self._raw_client.purchasesettlementnode(
            settlement_id_path_param,
            tree_id_path_param,
            node_id_path_param,
            settlement_id=settlement_id,
            tree_id=tree_id,
            node_id=node_id,
            request_options=request_options,
        )
        return _response.data

    def listtrees(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProgressionV1ListTreesResponse:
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
        ProgressionV1ListTreesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.listtrees()
        """
        _response = self._raw_client.listtrees(request_options=request_options)
        return _response.data

    def createtree(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.createtree(
            name="name",
        )
        """
        _response = self._raw_client.createtree(
            name=name, description=description, nodes=nodes, edges=edges, request_options=request_options
        )
        return _response.data

    def gettree(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.gettree(
            id="id",
        )
        """
        _response = self._raw_client.gettree(id, request_options=request_options)
        return _response.data

    def updatetree(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.progressionservice.updatetree(
            id="id",
        )
        """
        _response = self._raw_client.updatetree(
            id, name=name, description=description, nodes=nodes, edges=edges, request_options=request_options
        )
        return _response.data


class AsyncProgressionserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgressionserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgressionserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgressionserviceClient
        """
        return self._raw_client

    async def getpointprogress(
        self, point_id: str, side: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.getpointprogress(
                point_id="point_id",
                side="side",
                tree_id="tree_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getpointprogress(point_id, side, tree_id, request_options=request_options)
        return _response.data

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
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.purchasepointnode(
                point_id_path_param="point_id",
                side="side",
                tree_id_path_param="tree_id",
                node_id_path_param="node_id",
                point_id="point_id",
                tree_id="tree_id",
                node_id="node_id",
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.purchasepointnode(
            point_id_path_param,
            side,
            tree_id_path_param,
            node_id_path_param,
            point_id=point_id,
            tree_id=tree_id,
            node_id=node_id,
            settlement_id=settlement_id,
            request_options=request_options,
        )
        return _response.data

    async def listpresets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1ListPresetsResponse:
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
        ProgressionV1ListPresetsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.listpresets()


        asyncio.run(main())
        """
        _response = await self._raw_client.listpresets(request_options=request_options)
        return _response.data

    async def createpreset(
        self,
        *,
        name: str,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.createpreset(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createpreset(name=name, tree_ids=tree_ids, request_options=request_options)
        return _response.data

    async def getpreset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.getpreset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getpreset(id, request_options=request_options)
        return _response.data

    async def updatepreset(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tree_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentPreset:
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
        ProgressionV1TalentPreset
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.updatepreset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatepreset(
            id, name=name, tree_ids=tree_ids, request_options=request_options
        )
        return _response.data

    async def getsettlementprogress(
        self, settlement_id: str, tree_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.getsettlementprogress(
                settlement_id="settlement_id",
                tree_id="tree_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getsettlementprogress(
            settlement_id, tree_id, request_options=request_options
        )
        return _response.data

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
    ) -> ProgressionV1TalentProgress:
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
        ProgressionV1TalentProgress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.purchasesettlementnode(
                settlement_id_path_param="settlement_id",
                tree_id_path_param="tree_id",
                node_id_path_param="node_id",
                settlement_id="settlement_id",
                tree_id="tree_id",
                node_id="node_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.purchasesettlementnode(
            settlement_id_path_param,
            tree_id_path_param,
            node_id_path_param,
            settlement_id=settlement_id,
            tree_id=tree_id,
            node_id=node_id,
            request_options=request_options,
        )
        return _response.data

    async def listtrees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1ListTreesResponse:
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
        ProgressionV1ListTreesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.listtrees()


        asyncio.run(main())
        """
        _response = await self._raw_client.listtrees(request_options=request_options)
        return _response.data

    async def createtree(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.createtree(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createtree(
            name=name, description=description, nodes=nodes, edges=edges, request_options=request_options
        )
        return _response.data

    async def gettree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.gettree(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettree(id, request_options=request_options)
        return _response.data

    async def updatetree(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        nodes: typing.Optional[typing.Sequence[ProgressionV1TalentNode]] = OMIT,
        edges: typing.Optional[typing.Sequence[ProgressionV1TalentEdge]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressionV1TalentTree:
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
        ProgressionV1TalentTree
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.progressionservice.updatetree(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatetree(
            id, name=name, description=description, nodes=nodes, edges=edges, request_options=request_options
        )
        return _response.data
