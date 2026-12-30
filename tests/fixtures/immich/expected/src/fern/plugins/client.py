

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.plugin_method_response_dto import PluginMethodResponseDto
from ..types.plugin_response_dto import PluginResponseDto
from ..types.plugin_template_response_dto import PluginTemplateResponseDto
from ..types.workflow_trigger import WorkflowTrigger
from ..types.workflow_type import WorkflowType
from .raw_client import AsyncRawPluginsClient, RawPluginsClient


class PluginsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPluginsClient
        """
        return self._raw_client

    def search_plugins(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PluginResponseDto]:
        """
        Retrieve a list of plugins available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin is enabled

        id : typing.Optional[str]
            Plugin ID

        name : typing.Optional[str]

        title : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.plugins.search_plugins()
        """
        _response = self._raw_client.search_plugins(
            description=description,
            enabled=enabled,
            id=id,
            name=name,
            title=title,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def search_plugin_methods(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        plugin_name: typing.Optional[str] = None,
        plugin_version: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        type: typing.Optional[WorkflowType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PluginMethodResponseDto]:
        """
        Retrieve a list of plugin methods

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin method is enabled

        id : typing.Optional[str]
            Plugin method ID

        name : typing.Optional[str]

        plugin_name : typing.Optional[str]
            Plugin name

        plugin_version : typing.Optional[str]
            Plugin version

        title : typing.Optional[str]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger

        type : typing.Optional[WorkflowType]
            Workflow types

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginMethodResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.plugins.search_plugin_methods()
        """
        _response = self._raw_client.search_plugin_methods(
            description=description,
            enabled=enabled,
            id=id,
            name=name,
            plugin_name=plugin_name,
            plugin_version=plugin_version,
            title=title,
            trigger=trigger,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def search_plugin_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PluginTemplateResponseDto]:
        """
        Retrieve workflow templates provided by installed plugins

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginTemplateResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.plugins.search_plugin_templates()
        """
        _response = self._raw_client.search_plugin_templates(request_options=request_options)
        return _response.data

    def get_plugin(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> PluginResponseDto:
        """
        Retrieve information about a specific plugin by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.plugins.get_plugin(
            id="id",
        )
        """
        _response = self._raw_client.get_plugin(id, request_options=request_options)
        return _response.data


class AsyncPluginsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPluginsClient
        """
        return self._raw_client

    async def search_plugins(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PluginResponseDto]:
        """
        Retrieve a list of plugins available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin is enabled

        id : typing.Optional[str]
            Plugin ID

        name : typing.Optional[str]

        title : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.search_plugins()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_plugins(
            description=description,
            enabled=enabled,
            id=id,
            name=name,
            title=title,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def search_plugin_methods(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        plugin_name: typing.Optional[str] = None,
        plugin_version: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        type: typing.Optional[WorkflowType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PluginMethodResponseDto]:
        """
        Retrieve a list of plugin methods

        Parameters
        ----------
        description : typing.Optional[str]

        enabled : typing.Optional[bool]
            Whether the plugin method is enabled

        id : typing.Optional[str]
            Plugin method ID

        name : typing.Optional[str]

        plugin_name : typing.Optional[str]
            Plugin name

        plugin_version : typing.Optional[str]
            Plugin version

        title : typing.Optional[str]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger

        type : typing.Optional[WorkflowType]
            Workflow types

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginMethodResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.search_plugin_methods()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_plugin_methods(
            description=description,
            enabled=enabled,
            id=id,
            name=name,
            plugin_name=plugin_name,
            plugin_version=plugin_version,
            title=title,
            trigger=trigger,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def search_plugin_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PluginTemplateResponseDto]:
        """
        Retrieve workflow templates provided by installed plugins

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PluginTemplateResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.search_plugin_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_plugin_templates(request_options=request_options)
        return _response.data

    async def get_plugin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginResponseDto:
        """
        Retrieve information about a specific plugin by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.get_plugin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_plugin(id, request_options=request_options)
        return _response.data
