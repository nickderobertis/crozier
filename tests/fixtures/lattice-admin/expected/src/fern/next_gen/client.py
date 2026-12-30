

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.next_gen_health import NextGenHealth
from .raw_client import AsyncRawNextGenClient, RawNextGenClient


class NextGenClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNextGenClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNextGenClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNextGenClient
        """
        return self._raw_client

    def get_next_gen_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> NextGenHealth:
        """
        Returns aggregated health status of all enabled next-gen components

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NextGenHealth
            All components healthy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_next_gen_health()
        """
        _response = self._raw_client.get_next_gen_health(request_options=request_options)
        return _response.data

    def get_edge_cache_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_edge_cache_stats()
        """
        _response = self._raw_client.get_edge_cache_stats(request_options=request_options)
        return _response.data

    def get_edge_cache_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_edge_cache_health()
        """
        _response = self._raw_client.get_edge_cache_health(request_options=request_options)
        return _response.data

    def get_geo_regions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_geo_regions()
        """
        _response = self._raw_client.get_geo_regions(request_options=request_options)
        return _response.data

    def get_geo_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_geo_stats()
        """
        _response = self._raw_client.get_geo_stats(request_options=request_options)
        return _response.data

    def get_geo_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_geo_health()
        """
        _response = self._raw_client.get_geo_health(request_options=request_options)
        return _response.data

    def list_edge_functions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.list_edge_functions()
        """
        _response = self._raw_client.list_edge_functions(request_options=request_options)
        return _response.data

    def get_edge_function_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_edge_function_stats()
        """
        _response = self._raw_client.get_edge_function_stats(request_options=request_options)
        return _response.data

    def get_edge_function_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_edge_function_health()
        """
        _response = self._raw_client.get_edge_function_health(request_options=request_options)
        return _response.data

    def get_grpc_web_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_grpc_web_stats()
        """
        _response = self._raw_client.get_grpc_web_stats(request_options=request_options)
        return _response.data

    def get_grpc_web_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_grpc_web_health()
        """
        _response = self._raw_client.get_grpc_web_health(request_options=request_options)
        return _response.data

    def get_protocol_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_protocol_stats()
        """
        _response = self._raw_client.get_protocol_stats(request_options=request_options)
        return _response.data

    def get_protocol_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_protocol_health()
        """
        _response = self._raw_client.get_protocol_health(request_options=request_options)
        return _response.data

    def get_git_ops_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_git_ops_status()
        """
        _response = self._raw_client.get_git_ops_status(request_options=request_options)
        return _response.data

    def get_git_ops_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_git_ops_health()
        """
        _response = self._raw_client.get_git_ops_health(request_options=request_options)
        return _response.data

    def get_graph_ql_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_graph_ql_stats()
        """
        _response = self._raw_client.get_graph_ql_stats(request_options=request_options)
        return _response.data

    def get_graph_ql_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.next_gen.get_graph_ql_health()
        """
        _response = self._raw_client.get_graph_ql_health(request_options=request_options)
        return _response.data


class AsyncNextGenClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNextGenClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNextGenClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNextGenClient
        """
        return self._raw_client

    async def get_next_gen_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> NextGenHealth:
        """
        Returns aggregated health status of all enabled next-gen components

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NextGenHealth
            All components healthy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_next_gen_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_next_gen_health(request_options=request_options)
        return _response.data

    async def get_edge_cache_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_edge_cache_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_cache_stats(request_options=request_options)
        return _response.data

    async def get_edge_cache_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_edge_cache_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_cache_health(request_options=request_options)
        return _response.data

    async def get_geo_regions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_geo_regions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_geo_regions(request_options=request_options)
        return _response.data

    async def get_geo_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_geo_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_geo_stats(request_options=request_options)
        return _response.data

    async def get_geo_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_geo_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_geo_health(request_options=request_options)
        return _response.data

    async def list_edge_functions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.list_edge_functions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_edge_functions(request_options=request_options)
        return _response.data

    async def get_edge_function_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_edge_function_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_function_stats(request_options=request_options)
        return _response.data

    async def get_edge_function_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_edge_function_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_edge_function_health(request_options=request_options)
        return _response.data

    async def get_grpc_web_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_grpc_web_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_grpc_web_stats(request_options=request_options)
        return _response.data

    async def get_grpc_web_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_grpc_web_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_grpc_web_health(request_options=request_options)
        return _response.data

    async def get_protocol_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_protocol_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_protocol_stats(request_options=request_options)
        return _response.data

    async def get_protocol_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_protocol_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_protocol_health(request_options=request_options)
        return _response.data

    async def get_git_ops_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_git_ops_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_git_ops_status(request_options=request_options)
        return _response.data

    async def get_git_ops_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_git_ops_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_git_ops_health(request_options=request_options)
        return _response.data

    async def get_graph_ql_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_graph_ql_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_graph_ql_stats(request_options=request_options)
        return _response.data

    async def get_graph_ql_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.next_gen.get_graph_ql_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_graph_ql_health(request_options=request_options)
        return _response.data
