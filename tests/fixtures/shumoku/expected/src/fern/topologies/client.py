

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.delete_topology_result import DeleteTopologyResult
from ..types.ok_result import OkResult
from ..types.parsed_topology import ParsedTopology
from ..types.resolved_topology import ResolvedTopology
from ..types.topology import Topology
from ..types.topology_composition import TopologyComposition
from ..types.topology_context import TopologyContext
from ..types.topology_display_settings import TopologyDisplaySettings
from ..types.topology_graph import TopologyGraph
from ..types.topology_list import TopologyList
from ..types.topology_render import TopologyRender
from ..types.topology_view import TopologyView
from .raw_client import AsyncRawTopologiesClient, RawTopologiesClient
from .types.get_topologies_by_id_export_request_format import GetTopologiesByIdExportRequestFormat
from .types.put_topologies_by_id_composition_request_composition_mode import (
    PutTopologiesByIdCompositionRequestCompositionMode,
)
from .types.put_topologies_by_id_composition_request_scope import PutTopologiesByIdCompositionRequestScope
from .types.put_topologies_by_id_composition_request_scope_mode import PutTopologiesByIdCompositionRequestScopeMode
from .types.update_topology_display_settings_edge_style import UpdateTopologyDisplaySettingsEdgeStyle
from .types.update_topology_display_settings_spline_mode import UpdateTopologyDisplaySettingsSplineMode


OMIT = typing.cast(typing.Any, ...)


class TopologiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologiesClient
        """
        return self._raw_client

    def get_topologies(self, *, request_options: typing.Optional[RequestOptions] = None) -> TopologyList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyList
            Topology shells ordered by name

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies()
        """
        _response = self._raw_client.get_topologies(request_options=request_options)
        return _response.data

    def post_topologies(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Topology:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Created topology shell

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.post_topologies(
            name="name",
        )
        """
        _response = self._raw_client.post_topologies(name=name, request_options=request_options)
        return _response.data

    def get_topologies_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Topology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Topology shell

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id(id, request_options=request_options)
        return _response.data

    def put_topologies_by_id(
        self, id: str, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Topology:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Updated topology shell

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.put_topologies_by_id(
            id="id",
        )
        """
        _response = self._raw_client.put_topologies_by_id(id, name=name, request_options=request_options)
        return _response.data

    def delete_topologies_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologyResult
            Topology deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.delete_topologies_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_topologies_by_id(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_resolved(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedTopology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedTopology
            Resolved graph

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_resolved(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_resolved(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_display_settings(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyDisplaySettings:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyDisplaySettings
            Display settings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_display_settings(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_display_settings(id, request_options=request_options)
        return _response.data

    def put_topologies_by_id_display_settings(
        self,
        id: str,
        *,
        edge_style: typing.Optional[UpdateTopologyDisplaySettingsEdgeStyle] = OMIT,
        spline_mode: typing.Optional[UpdateTopologyDisplaySettingsSplineMode] = OMIT,
        hide_disconnected: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OkResult:
        """
        Parameters
        ----------
        id : str

        edge_style : typing.Optional[UpdateTopologyDisplaySettingsEdgeStyle]

        spline_mode : typing.Optional[UpdateTopologyDisplaySettingsSplineMode]

        hide_disconnected : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResult
            Settings updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.put_topologies_by_id_display_settings(
            id="id",
        )
        """
        _response = self._raw_client.put_topologies_by_id_display_settings(
            id,
            edge_style=edge_style,
            spline_mode=spline_mode,
            hide_disconnected=hide_disconnected,
            request_options=request_options,
        )
        return _response.data

    def get_topologies_by_id_parsed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParsedTopology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsedTopology
            Get parsed topology and layout

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_parsed(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_parsed(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_graph(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Get the resolved topology graph

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_graph(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_graph(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_view(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyView:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyView
            Get graph and server-baked layout

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_view(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_view(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_render(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyRender:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyRender
            Render a topology for embedding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_render(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_render(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_export(
        self,
        id: str,
        *,
        format: GetTopologiesByIdExportRequestFormat,
        sheet: typing.Optional[str] = None,
        scale: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        format : GetTopologiesByIdExportRequestFormat

        sheet : typing.Optional[str]

        scale : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Rendered topology file

        Examples
        --------
        from fern.topologies import GetTopologiesByIdExportRequestFormat

        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_export(
            id="id",
            format=GetTopologiesByIdExportRequestFormat.SVG,
        )
        """
        with self._raw_client.get_topologies_by_id_export(
            id, format=format, sheet=sheet, scale=scale, request_options=request_options
        ) as r:
            yield from r.data

    def get_topologies_by_id_context(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Get simplified topology context

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_context(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_context(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_composition(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyComposition:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyComposition
            Topology composition policy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.get_topologies_by_id_composition(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_composition(id, request_options=request_options)
        return _response.data

    def put_topologies_by_id_composition(
        self,
        id: str,
        *,
        scope_mode: typing.Optional[PutTopologiesByIdCompositionRequestScopeMode] = OMIT,
        scope_source_id: typing.Optional[str] = OMIT,
        scope: typing.Optional[PutTopologiesByIdCompositionRequestScope] = OMIT,
        composition_mode: typing.Optional[PutTopologiesByIdCompositionRequestCompositionMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopologyComposition:
        """
        Parameters
        ----------
        id : str

        scope_mode : typing.Optional[PutTopologiesByIdCompositionRequestScopeMode]

        scope_source_id : typing.Optional[str]

        scope : typing.Optional[PutTopologiesByIdCompositionRequestScope]

        composition_mode : typing.Optional[PutTopologiesByIdCompositionRequestCompositionMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyComposition
            Updated composition policy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topologies.put_topologies_by_id_composition(
            id="id",
        )
        """
        _response = self._raw_client.put_topologies_by_id_composition(
            id,
            scope_mode=scope_mode,
            scope_source_id=scope_source_id,
            scope=scope,
            composition_mode=composition_mode,
            request_options=request_options,
        )
        return _response.data


class AsyncTopologiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologiesClient
        """
        return self._raw_client

    async def get_topologies(self, *, request_options: typing.Optional[RequestOptions] = None) -> TopologyList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyList
            Topology shells ordered by name

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies(request_options=request_options)
        return _response.data

    async def post_topologies(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Topology:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Created topology shell

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.post_topologies(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies(name=name, request_options=request_options)
        return _response.data

    async def get_topologies_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Topology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Topology shell

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id(id, request_options=request_options)
        return _response.data

    async def put_topologies_by_id(
        self, id: str, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Topology:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Topology
            Updated topology shell

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.put_topologies_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_id(id, name=name, request_options=request_options)
        return _response.data

    async def delete_topologies_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologyResult
            Topology deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.delete_topologies_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_resolved(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedTopology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedTopology
            Resolved graph

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_resolved(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_resolved(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_display_settings(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyDisplaySettings:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyDisplaySettings
            Display settings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_display_settings(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_display_settings(id, request_options=request_options)
        return _response.data

    async def put_topologies_by_id_display_settings(
        self,
        id: str,
        *,
        edge_style: typing.Optional[UpdateTopologyDisplaySettingsEdgeStyle] = OMIT,
        spline_mode: typing.Optional[UpdateTopologyDisplaySettingsSplineMode] = OMIT,
        hide_disconnected: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OkResult:
        """
        Parameters
        ----------
        id : str

        edge_style : typing.Optional[UpdateTopologyDisplaySettingsEdgeStyle]

        spline_mode : typing.Optional[UpdateTopologyDisplaySettingsSplineMode]

        hide_disconnected : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResult
            Settings updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.put_topologies_by_id_display_settings(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_id_display_settings(
            id,
            edge_style=edge_style,
            spline_mode=spline_mode,
            hide_disconnected=hide_disconnected,
            request_options=request_options,
        )
        return _response.data

    async def get_topologies_by_id_parsed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParsedTopology:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsedTopology
            Get parsed topology and layout

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_parsed(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_parsed(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_graph(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Get the resolved topology graph

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_graph(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_graph(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_view(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyView:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyView
            Get graph and server-baked layout

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_view(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_view(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_render(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyRender:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyRender
            Render a topology for embedding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_render(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_render(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_export(
        self,
        id: str,
        *,
        format: GetTopologiesByIdExportRequestFormat,
        sheet: typing.Optional[str] = None,
        scale: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        format : GetTopologiesByIdExportRequestFormat

        sheet : typing.Optional[str]

        scale : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Rendered topology file

        Examples
        --------
        import asyncio

        from fern.topologies import GetTopologiesByIdExportRequestFormat

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_export(
                id="id",
                format=GetTopologiesByIdExportRequestFormat.SVG,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_topologies_by_id_export(
            id, format=format, sheet=sheet, scale=scale, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_topologies_by_id_context(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Get simplified topology context

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_context(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_context(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_composition(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyComposition:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyComposition
            Topology composition policy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.get_topologies_by_id_composition(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_composition(id, request_options=request_options)
        return _response.data

    async def put_topologies_by_id_composition(
        self,
        id: str,
        *,
        scope_mode: typing.Optional[PutTopologiesByIdCompositionRequestScopeMode] = OMIT,
        scope_source_id: typing.Optional[str] = OMIT,
        scope: typing.Optional[PutTopologiesByIdCompositionRequestScope] = OMIT,
        composition_mode: typing.Optional[PutTopologiesByIdCompositionRequestCompositionMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopologyComposition:
        """
        Parameters
        ----------
        id : str

        scope_mode : typing.Optional[PutTopologiesByIdCompositionRequestScopeMode]

        scope_source_id : typing.Optional[str]

        scope : typing.Optional[PutTopologiesByIdCompositionRequestScope]

        composition_mode : typing.Optional[PutTopologiesByIdCompositionRequestCompositionMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyComposition
            Updated composition policy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topologies.put_topologies_by_id_composition(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_id_composition(
            id,
            scope_mode=scope_mode,
            scope_source_id=scope_source_id,
            scope=scope,
            composition_mode=composition_mode,
            request_options=request_options,
        )
        return _response.data
