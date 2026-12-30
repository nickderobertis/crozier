

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawServiceDiscoveryClient, RawServiceDiscoveryClient


class ServiceDiscoveryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServiceDiscoveryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServiceDiscoveryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServiceDiscoveryClient
        """
        return self._raw_client

    def get_open_api_contract(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenAPI 3.1 document

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.service_discovery.get_open_api_contract()
        """
        _response = self._raw_client.get_open_api_contract(request_options=request_options)
        return _response.data

    def get_agent_skills(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Anonymous stable Markdown navigation guide. Dynamic Task discovery remains in the task-type JSON APIs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Stable agent API bootstrap document

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.service_discovery.get_agent_skills()
        """
        _response = self._raw_client.get_agent_skills(request_options=request_options)
        return _response.data


class AsyncServiceDiscoveryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServiceDiscoveryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServiceDiscoveryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServiceDiscoveryClient
        """
        return self._raw_client

    async def get_open_api_contract(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenAPI 3.1 document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_discovery.get_open_api_contract()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_api_contract(request_options=request_options)
        return _response.data

    async def get_agent_skills(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Anonymous stable Markdown navigation guide. Dynamic Task discovery remains in the task-type JSON APIs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Stable agent API bootstrap document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_discovery.get_agent_skills()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agent_skills(request_options=request_options)
        return _response.data
