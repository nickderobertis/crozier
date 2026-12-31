

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.identity_info import IdentityInfo
from ..types.node_capabilities import NodeCapabilities
from .raw_client import AsyncRawCommonClient, RawCommonClient
from .types.get_health_response import GetHealthResponse


class CommonClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCommonClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCommonClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCommonClient
        """
        return self._raw_client

    def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetHealthResponse:
        """
        Returns a static `{"status":"ok","service":"froglet"}` body. Suitable for use as a liveness probe.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthResponse
            Node is healthy.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.common.get_health()
        """
        _response = self._raw_client.get_health(request_options=request_options)
        return _response.data

    def get_node_capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> NodeCapabilities:
        """
        Returns the full capability set of this node: version, identity, transport endpoints, execution runtimes, resource limits, payment backend, and FaaS features. Requesters use this to decide whether a node is compatible with their workload.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NodeCapabilities
            Capability advertisement.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.common.get_node_capabilities()
        """
        _response = self._raw_client.get_node_capabilities(request_options=request_options)
        return _response.data

    def get_node_identity(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentityInfo:
        """
        Returns the node's stable identifier and x-only secp256k1 public key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityInfo
            Node identity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.common.get_node_identity()
        """
        _response = self._raw_client.get_node_identity(request_options=request_options)
        return _response.data

    def get_open_api_spec(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns the OpenAPI specification for this node's API. The spec is served as YAML from the same source embedded in the running binary. Use this endpoint to discover the exact schema supported by a node.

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
            token="YOUR_TOKEN",
        )
        client.common.get_open_api_spec()
        """
        _response = self._raw_client.get_open_api_spec(request_options=request_options)
        return _response.data


class AsyncCommonClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCommonClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCommonClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCommonClient
        """
        return self._raw_client

    async def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetHealthResponse:
        """
        Returns a static `{"status":"ok","service":"froglet"}` body. Suitable for use as a liveness probe.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthResponse
            Node is healthy.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.common.get_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health(request_options=request_options)
        return _response.data

    async def get_node_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NodeCapabilities:
        """
        Returns the full capability set of this node: version, identity, transport endpoints, execution runtimes, resource limits, payment backend, and FaaS features. Requesters use this to decide whether a node is compatible with their workload.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NodeCapabilities
            Capability advertisement.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.common.get_node_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_node_capabilities(request_options=request_options)
        return _response.data

    async def get_node_identity(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentityInfo:
        """
        Returns the node's stable identifier and x-only secp256k1 public key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityInfo
            Node identity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.common.get_node_identity()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_node_identity(request_options=request_options)
        return _response.data

    async def get_open_api_spec(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns the OpenAPI specification for this node's API. The spec is served as YAML from the same source embedded in the running binary. Use this endpoint to discover the exact schema supported by a node.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.common.get_open_api_spec()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_api_spec(request_options=request_options)
        return _response.data
