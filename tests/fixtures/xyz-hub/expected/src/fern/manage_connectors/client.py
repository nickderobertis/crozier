

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.connector_config import ConnectorConfig
from ..types.connector_config_connection_settings import ConnectorConfigConnectionSettings
from ..types.connector_config_default_event_types_item import ConnectorConfigDefaultEventTypesItem
from ..types.connector_config_remote_function import ConnectorConfigRemoteFunction
from ..types.remote_function_config import RemoteFunctionConfig
from ..types.storage_capabilities import StorageCapabilities
from .raw_client import AsyncRawManageConnectorsClient, RawManageConnectorsClient


OMIT = typing.cast(typing.Any, ...)


class ManageConnectorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageConnectorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageConnectorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageConnectorsClient
        """
        return self._raw_client

    def get_connectors(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ConnectorConfig]:
        """
        Lists the connectors, which the current authenticated user has access to.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Only query selected resources by id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ConnectorConfig]
            The list of connectors

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_connectors.get_connectors()
        """
        _response = self._raw_client.get_connectors(id=id, request_options=request_options)
        return _response.data

    def post_connector(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectorConfig:
        """
        Creates a new connector.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        from fern import (
            FernApi,
            RemoteFunctionConfig,
            RemoteFunctionConfigType,
            StorageCapabilities,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_connectors.post_connector(
            id="my-custom-unique-id",
            params={
                "ecps": "myEncryptedAndVeryLongEcpsString",
                "autoIndexing": True,
                "propertySearch": True,
                "mvtSupport": True,
            },
            capabilities=StorageCapabilities(
                preserialized_response_support=True,
                relocation_support=True,
                property_search=True,
                searchable_properties_configuration=True,
                clustering_types=["hexbin", "quad", "quadbin"],
            ),
            remote_functions={
                "eu-west-1": RemoteFunctionConfig(
                    type=RemoteFunctionConfigType.AWS_LAMBDA,
                    id="test1",
                )
            },
            contact_emails=["MY_TEAM_E-MAIL@here.com", "DEVELOPER_E-MAIL@here.com"],
        )
        """
        _response = self._raw_client.post_connector(
            id=id,
            active=active,
            skip_auto_disable=skip_auto_disable,
            trusted=trusted,
            params=params,
            capabilities=capabilities,
            remote_functions=remote_functions,
            remote_function=remote_function,
            connection_settings=connection_settings,
            default_event_types=default_event_types,
            contact_emails=contact_emails,
            request_options=request_options,
        )
        return _response.data

    def get_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectorConfig:
        """
        Returns the connector definition

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_connectors.get_connector(
            connector_id="connectorId",
        )
        """
        _response = self._raw_client.get_connector(connector_id, request_options=request_options)
        return _response.data

    def delete_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectorConfig:
        """
        Deletes a connector configuration.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_connectors.delete_connector(
            connector_id="connectorId",
        )
        """
        _response = self._raw_client.delete_connector(connector_id, request_options=request_options)
        return _response.data

    def patch_connector(
        self,
        connector_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectorConfig:
        """
        Updates a connector.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        from fern import (
            FernApi,
            RemoteFunctionConfig,
            RemoteFunctionConfigType,
            StorageCapabilities,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_connectors.patch_connector(
            connector_id="connectorId",
            id="my-custom-unique-id",
            params={
                "ecps": "myEncryptedAndVeryLongEcpsString",
                "autoIndexing": True,
                "propertySearch": True,
                "mvtSupport": True,
            },
            capabilities=StorageCapabilities(
                preserialized_response_support=True,
                relocation_support=True,
                property_search=True,
                searchable_properties_configuration=True,
                clustering_types=["hexbin", "quad", "quadbin"],
            ),
            remote_functions={
                "eu-west-1": RemoteFunctionConfig(
                    type=RemoteFunctionConfigType.AWS_LAMBDA,
                    id="test1",
                )
            },
            contact_emails=["MY_TEAM_E-MAIL@here.com", "DEVELOPER_E-MAIL@here.com"],
        )
        """
        _response = self._raw_client.patch_connector(
            connector_id,
            id=id,
            active=active,
            skip_auto_disable=skip_auto_disable,
            trusted=trusted,
            params=params,
            capabilities=capabilities,
            remote_functions=remote_functions,
            remote_function=remote_function,
            connection_settings=connection_settings,
            default_event_types=default_event_types,
            contact_emails=contact_emails,
            request_options=request_options,
        )
        return _response.data


class AsyncManageConnectorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageConnectorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageConnectorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageConnectorsClient
        """
        return self._raw_client

    async def get_connectors(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ConnectorConfig]:
        """
        Lists the connectors, which the current authenticated user has access to.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Only query selected resources by id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ConnectorConfig]
            The list of connectors

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_connectors.get_connectors()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connectors(id=id, request_options=request_options)
        return _response.data

    async def post_connector(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectorConfig:
        """
        Creates a new connector.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RemoteFunctionConfig,
            RemoteFunctionConfigType,
            StorageCapabilities,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_connectors.post_connector(
                id="my-custom-unique-id",
                params={
                    "ecps": "myEncryptedAndVeryLongEcpsString",
                    "autoIndexing": True,
                    "propertySearch": True,
                    "mvtSupport": True,
                },
                capabilities=StorageCapabilities(
                    preserialized_response_support=True,
                    relocation_support=True,
                    property_search=True,
                    searchable_properties_configuration=True,
                    clustering_types=["hexbin", "quad", "quadbin"],
                ),
                remote_functions={
                    "eu-west-1": RemoteFunctionConfig(
                        type=RemoteFunctionConfigType.AWS_LAMBDA,
                        id="test1",
                    )
                },
                contact_emails=["MY_TEAM_E-MAIL@here.com", "DEVELOPER_E-MAIL@here.com"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_connector(
            id=id,
            active=active,
            skip_auto_disable=skip_auto_disable,
            trusted=trusted,
            params=params,
            capabilities=capabilities,
            remote_functions=remote_functions,
            remote_function=remote_function,
            connection_settings=connection_settings,
            default_event_types=default_event_types,
            contact_emails=contact_emails,
            request_options=request_options,
        )
        return _response.data

    async def get_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectorConfig:
        """
        Returns the connector definition

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_connectors.get_connector(
                connector_id="connectorId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connector(connector_id, request_options=request_options)
        return _response.data

    async def delete_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConnectorConfig:
        """
        Deletes a connector configuration.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_connectors.delete_connector(
                connector_id="connectorId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_connector(connector_id, request_options=request_options)
        return _response.data

    async def patch_connector(
        self,
        connector_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectorConfig:
        """
        Updates a connector.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectorConfig
            The connector

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RemoteFunctionConfig,
            RemoteFunctionConfigType,
            StorageCapabilities,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_connectors.patch_connector(
                connector_id="connectorId",
                id="my-custom-unique-id",
                params={
                    "ecps": "myEncryptedAndVeryLongEcpsString",
                    "autoIndexing": True,
                    "propertySearch": True,
                    "mvtSupport": True,
                },
                capabilities=StorageCapabilities(
                    preserialized_response_support=True,
                    relocation_support=True,
                    property_search=True,
                    searchable_properties_configuration=True,
                    clustering_types=["hexbin", "quad", "quadbin"],
                ),
                remote_functions={
                    "eu-west-1": RemoteFunctionConfig(
                        type=RemoteFunctionConfigType.AWS_LAMBDA,
                        id="test1",
                    )
                },
                contact_emails=["MY_TEAM_E-MAIL@here.com", "DEVELOPER_E-MAIL@here.com"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_connector(
            connector_id,
            id=id,
            active=active,
            skip_auto_disable=skip_auto_disable,
            trusted=trusted,
            params=params,
            capabilities=capabilities,
            remote_functions=remote_functions,
            remote_function=remote_function,
            connection_settings=connection_settings,
            default_event_types=default_event_types,
            contact_emails=contact_emails,
            request_options=request_options,
        )
        return _response.data
