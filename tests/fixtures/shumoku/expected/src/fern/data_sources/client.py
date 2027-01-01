

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alert_list import AlertList
from ..types.attached_topology_list import AttachedTopologyList
from ..types.config_options_result import ConfigOptionsResult
from ..types.connection_info_result import ConnectionInfoResult
from ..types.connection_result import ConnectionResult
from ..types.data_source import DataSource
from ..types.data_source_list import DataSourceList
from ..types.data_source_plugin_list import DataSourcePluginList
from ..types.data_source_scan_result import DataSourceScanResult
from ..types.delete_data_source_result import DeleteDataSourceResult
from ..types.discovered_metric_list import DiscoveredMetricList
from ..types.filter_options import FilterOptions
from ..types.host_item_list import HostItemList
from ..types.host_list import HostList
from ..types.interface_neighbor_list import InterfaceNeighborList
from .raw_client import AsyncRawDataSourcesClient, RawDataSourcesClient
from .types.get_datasources_by_capability_by_capability_request_capability import (
    GetDatasourcesByCapabilityByCapabilityRequestCapability,
)
from .types.get_datasources_by_id_alerts_request_min_severity import GetDatasourcesByIdAlertsRequestMinSeverity


OMIT = typing.cast(typing.Any, ...)


class DataSourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDataSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDataSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDataSourcesClient
        """
        return self._raw_client

    def get_datasources_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> DataSourcePluginList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourcePluginList
            Registered plugin types and their form schemas

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_types()
        """
        _response = self._raw_client.get_datasources_types(request_options=request_options)
        return _response.data

    def get_datasources_by_capability_by_capability(
        self,
        capability: GetDatasourcesByCapabilityByCapabilityRequestCapability,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSourceList:
        """
        Parameters
        ----------
        capability : GetDatasourcesByCapabilityByCapabilityRequestCapability

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceList
            Configured data sources supporting the capability

        Examples
        --------
        from fern.data_sources import (
            GetDatasourcesByCapabilityByCapabilityRequestCapability,
        )

        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_capability_by_capability(
            capability=GetDatasourcesByCapabilityByCapabilityRequestCapability.TOPOLOGY,
        )
        """
        _response = self._raw_client.get_datasources_by_capability_by_capability(
            capability, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_config_options_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigOptionsResult:
        """
        Parameters
        ----------
        id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigOptionsResult
            Available values for the requested plugin schema field

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_config_options_by_key(
            id="id",
            key="key",
        )
        """
        _response = self._raw_client.get_datasources_by_id_config_options_by_key(
            id, key, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_connection_info(
        self, id: str, *, origin: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectionInfoResult:
        """
        Parameters
        ----------
        id : str

        origin : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionInfoResult
            Display-only connection information supplied by the plugin

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_connection_info(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id_connection_info(
            id, origin=origin, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_topologies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AttachedTopologyList:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttachedTopologyList
            Topologies currently using the data source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_topologies(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id_topologies(id, request_options=request_options)
        return _response.data

    def post_datasources_by_id_test(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectionResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionResult
            Connection test result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.post_datasources_by_id_test(
            id="id",
        )
        """
        _response = self._raw_client.post_datasources_by_id_test(id, request_options=request_options)
        return _response.data

    def get_datasources_by_id_hosts(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostList:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostList
            Hosts exposed by the plugin

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_hosts(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id_hosts(id, request_options=request_options)
        return _response.data

    def get_datasources_by_id_hosts_by_host_id_items(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostItemList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostItemList
            Host metric items

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_hosts_by_host_id_items(
            id="id",
            host_id="hostId",
        )
        """
        _response = self._raw_client.get_datasources_by_id_hosts_by_host_id_items(
            id, host_id, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_hosts_by_host_id_neighbors(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceNeighborList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterfaceNeighborList
            LLDP or CDP interface neighbors

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_hosts_by_host_id_neighbors(
            id="id",
            host_id="hostId",
        )
        """
        _response = self._raw_client.get_datasources_by_id_hosts_by_host_id_neighbors(
            id, host_id, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_hosts_by_host_id_metrics(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiscoveredMetricList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveredMetricList
            Metrics currently exposed for the host

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_hosts_by_host_id_metrics(
            id="id",
            host_id="hostId",
        )
        """
        _response = self._raw_client.get_datasources_by_id_hosts_by_host_id_metrics(
            id, host_id, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id_filter_options(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterOptions:
        """
        Compatibility endpoint for NetBox site and tag selectors. Prefer config-options for new plugins.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterOptions
            Available sites and tags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_filter_options(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id_filter_options(id, request_options=request_options)
        return _response.data

    def get_datasources_by_id_alerts(
        self,
        id: str,
        *,
        time_range: typing.Optional[int] = None,
        active_only: typing.Optional[str] = None,
        min_severity: typing.Optional[GetDatasourcesByIdAlertsRequestMinSeverity] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertList:
        """
        Parameters
        ----------
        id : str

        time_range : typing.Optional[int]

        active_only : typing.Optional[str]

        min_severity : typing.Optional[GetDatasourcesByIdAlertsRequestMinSeverity]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertList
            Alerts returned by the plugin

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id_alerts(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id_alerts(
            id,
            time_range=time_range,
            active_only=active_only,
            min_severity=min_severity,
            request_options=request_options,
        )
        return _response.data

    def post_datasources_by_id_scan(
        self,
        id: str,
        *,
        topology_id: typing.Optional[str] = OMIT,
        seeds: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSourceScanResult:
        """
        Parameters
        ----------
        id : str

        topology_id : typing.Optional[str]

        seeds : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceScanResult
            Scan snapshot and optional persisted observation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.post_datasources_by_id_scan(
            id="id",
        )
        """
        _response = self._raw_client.post_datasources_by_id_scan(
            id, topology_id=topology_id, seeds=seeds, request_options=request_options
        )
        return _response.data

    def get_datasources(self, *, request_options: typing.Optional[RequestOptions] = None) -> DataSourceList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceList
            Configured data sources ordered by creation time

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources()
        """
        _response = self._raw_client.get_datasources(request_options=request_options)
        return _response.data

    def post_datasources(
        self, *, name: str, type: str, config_json: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DataSource:
        """
        Parameters
        ----------
        name : str

        type : str

        config_json : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Created data source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.post_datasources(
            name="name",
            type="type",
            config_json="configJson",
        )
        """
        _response = self._raw_client.post_datasources(
            name=name, type=type, config_json=config_json, request_options=request_options
        )
        return _response.data

    def get_datasources_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DataSource:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Configured data source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.get_datasources_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_datasources_by_id(id, request_options=request_options)
        return _response.data

    def put_datasources_by_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        config_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSource:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        type : typing.Optional[str]

        config_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Updated data source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.put_datasources_by_id(
            id="id",
        )
        """
        _response = self._raw_client.put_datasources_by_id(
            id, name=name, type=type, config_json=config_json, request_options=request_options
        )
        return _response.data

    def delete_datasources_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteDataSourceResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteDataSourceResult
            Data source deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.data_sources.delete_datasources_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_datasources_by_id(id, request_options=request_options)
        return _response.data


class AsyncDataSourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDataSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDataSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDataSourcesClient
        """
        return self._raw_client

    async def get_datasources_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataSourcePluginList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourcePluginList
            Registered plugin types and their form schemas

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_types(request_options=request_options)
        return _response.data

    async def get_datasources_by_capability_by_capability(
        self,
        capability: GetDatasourcesByCapabilityByCapabilityRequestCapability,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSourceList:
        """
        Parameters
        ----------
        capability : GetDatasourcesByCapabilityByCapabilityRequestCapability

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceList
            Configured data sources supporting the capability

        Examples
        --------
        import asyncio

        from fern.data_sources import (
            GetDatasourcesByCapabilityByCapabilityRequestCapability,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_capability_by_capability(
                capability=GetDatasourcesByCapabilityByCapabilityRequestCapability.TOPOLOGY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_capability_by_capability(
            capability, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_config_options_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigOptionsResult:
        """
        Parameters
        ----------
        id : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigOptionsResult
            Available values for the requested plugin schema field

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_config_options_by_key(
                id="id",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_config_options_by_key(
            id, key, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_connection_info(
        self, id: str, *, origin: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectionInfoResult:
        """
        Parameters
        ----------
        id : str

        origin : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionInfoResult
            Display-only connection information supplied by the plugin

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_connection_info(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_connection_info(
            id, origin=origin, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_topologies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AttachedTopologyList:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttachedTopologyList
            Topologies currently using the data source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_topologies(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_topologies(id, request_options=request_options)
        return _response.data

    async def post_datasources_by_id_test(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectionResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionResult
            Connection test result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.post_datasources_by_id_test(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_datasources_by_id_test(id, request_options=request_options)
        return _response.data

    async def get_datasources_by_id_hosts(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostList:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostList
            Hosts exposed by the plugin

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_hosts(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_hosts(id, request_options=request_options)
        return _response.data

    async def get_datasources_by_id_hosts_by_host_id_items(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostItemList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostItemList
            Host metric items

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_hosts_by_host_id_items(
                id="id",
                host_id="hostId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_hosts_by_host_id_items(
            id, host_id, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_hosts_by_host_id_neighbors(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceNeighborList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterfaceNeighborList
            LLDP or CDP interface neighbors

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_hosts_by_host_id_neighbors(
                id="id",
                host_id="hostId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_hosts_by_host_id_neighbors(
            id, host_id, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_hosts_by_host_id_metrics(
        self, id: str, host_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiscoveredMetricList:
        """
        Parameters
        ----------
        id : str

        host_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveredMetricList
            Metrics currently exposed for the host

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_hosts_by_host_id_metrics(
                id="id",
                host_id="hostId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_hosts_by_host_id_metrics(
            id, host_id, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id_filter_options(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterOptions:
        """
        Compatibility endpoint for NetBox site and tag selectors. Prefer config-options for new plugins.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterOptions
            Available sites and tags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_filter_options(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_filter_options(id, request_options=request_options)
        return _response.data

    async def get_datasources_by_id_alerts(
        self,
        id: str,
        *,
        time_range: typing.Optional[int] = None,
        active_only: typing.Optional[str] = None,
        min_severity: typing.Optional[GetDatasourcesByIdAlertsRequestMinSeverity] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertList:
        """
        Parameters
        ----------
        id : str

        time_range : typing.Optional[int]

        active_only : typing.Optional[str]

        min_severity : typing.Optional[GetDatasourcesByIdAlertsRequestMinSeverity]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertList
            Alerts returned by the plugin

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id_alerts(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id_alerts(
            id,
            time_range=time_range,
            active_only=active_only,
            min_severity=min_severity,
            request_options=request_options,
        )
        return _response.data

    async def post_datasources_by_id_scan(
        self,
        id: str,
        *,
        topology_id: typing.Optional[str] = OMIT,
        seeds: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSourceScanResult:
        """
        Parameters
        ----------
        id : str

        topology_id : typing.Optional[str]

        seeds : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceScanResult
            Scan snapshot and optional persisted observation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.post_datasources_by_id_scan(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_datasources_by_id_scan(
            id, topology_id=topology_id, seeds=seeds, request_options=request_options
        )
        return _response.data

    async def get_datasources(self, *, request_options: typing.Optional[RequestOptions] = None) -> DataSourceList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSourceList
            Configured data sources ordered by creation time

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources(request_options=request_options)
        return _response.data

    async def post_datasources(
        self, *, name: str, type: str, config_json: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DataSource:
        """
        Parameters
        ----------
        name : str

        type : str

        config_json : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Created data source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.post_datasources(
                name="name",
                type="type",
                config_json="configJson",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_datasources(
            name=name, type=type, config_json=config_json, request_options=request_options
        )
        return _response.data

    async def get_datasources_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataSource:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Configured data source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.get_datasources_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datasources_by_id(id, request_options=request_options)
        return _response.data

    async def put_datasources_by_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        config_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSource:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        type : typing.Optional[str]

        config_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSource
            Updated data source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.put_datasources_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_datasources_by_id(
            id, name=name, type=type, config_json=config_json, request_options=request_options
        )
        return _response.data

    async def delete_datasources_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteDataSourceResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteDataSourceResult
            Data source deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data_sources.delete_datasources_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_datasources_by_id(id, request_options=request_options)
        return _response.data
