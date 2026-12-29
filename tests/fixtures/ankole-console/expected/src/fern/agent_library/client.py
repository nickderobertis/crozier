

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.agent_library_capabilities_response import AgentLibraryCapabilitiesResponse
from .raw_client import AsyncRawAgentLibraryClient, RawAgentLibraryClient


OMIT = typing.cast(typing.Any, ...)


class AgentLibraryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentLibraryClient
        """
        return self._raw_client

    def ankole_web_agent_library_capability_controller_put_agent_plugin_override(
        self,
        agent_uid: str,
        id: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        id : str


        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_put_agent_plugin_override(
            agent_uid="agent_uid",
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_put_agent_plugin_override(
            agent_uid, id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_capability_controller_agent_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_agent_index(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_agent_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_capability_controller_put_global_skill(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        id : str


        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_put_global_skill(
            id="id",
            enabled=True,
        )
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_put_global_skill(
            id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_capability_controller_put_agent_skill_override(
        self,
        agent_uid: str,
        id: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        id : str


        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_put_agent_skill_override(
            agent_uid="agent_uid",
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_put_agent_skill_override(
            agent_uid, id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_capability_controller_put_global_agent_plugin(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        id : str


        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_put_global_agent_plugin(
            id="id",
            enabled=True,
        )
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_put_global_agent_plugin(
            id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def ankole_web_agent_library_capability_controller_global_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.agent_library.ankole_web_agent_library_capability_controller_global_index()
        """
        _response = self._raw_client.ankole_web_agent_library_capability_controller_global_index(
            request_options=request_options
        )
        return _response.data


class AsyncAgentLibraryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentLibraryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentLibraryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentLibraryClient
        """
        return self._raw_client

    async def ankole_web_agent_library_capability_controller_put_agent_plugin_override(
        self,
        agent_uid: str,
        id: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        id : str


        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_put_agent_plugin_override(
                agent_uid="agent_uid",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_put_agent_plugin_override(
            agent_uid, id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_capability_controller_agent_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_agent_index(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_agent_index(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_capability_controller_put_global_skill(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        id : str


        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_put_global_skill(
                id="id",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_put_global_skill(
            id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_capability_controller_put_agent_skill_override(
        self,
        agent_uid: str,
        id: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        agent_uid : str


        id : str


        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_put_agent_skill_override(
                agent_uid="agent_uid",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_put_agent_skill_override(
            agent_uid, id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_capability_controller_put_global_agent_plugin(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        id : str


        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_put_global_agent_plugin(
                id="id",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_put_global_agent_plugin(
            id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def ankole_web_agent_library_capability_controller_global_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentLibraryCapabilitiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentLibraryCapabilitiesResponse
            Agent Library capabilities

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.agent_library.ankole_web_agent_library_capability_controller_global_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_library_capability_controller_global_index(
            request_options=request_options
        )
        return _response.data
