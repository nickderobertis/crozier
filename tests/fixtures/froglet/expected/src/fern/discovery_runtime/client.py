

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDiscoveryRuntimeClient, RawDiscoveryRuntimeClient


OMIT = typing.cast(typing.Any, ...)


class DiscoveryRuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDiscoveryRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDiscoveryRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDiscoveryRuntimeClient
        """
        return self._raw_client

    def runtime_search(
        self,
        *,
        offer_kind: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Searches the configured marketplace. Requires `FROGLET_MARKETPLACE_URL` to be set. REST marketplaces are queried through `/v1/offers` and `/v1/providers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.search` deal flow.

        Parameters
        ----------
        offer_kind : typing.Optional[str]
            Filter by offer kind (e.g. `compute.execution.v1`).

        runtime : typing.Optional[str]
            Filter by execution runtime (e.g. `python`, `wasm`).

        limit : typing.Optional[int]
            Maximum number of results (default 20).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Search results (structure determined by marketplace).

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.discovery_runtime.runtime_search()
        """
        _response = self._raw_client.runtime_search(
            offer_kind=offer_kind, runtime=runtime, limit=limit, request_options=request_options
        )
        return _response.data

    def runtime_get_provider_details(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Fetches descriptor and offer details for a specific provider through the configured marketplace. Requires `FROGLET_MARKETPLACE_URL`. REST marketplaces are queried through `/v1/providers/{provider_id}` and `/v1/offers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.provider` deal flow.

        Parameters
        ----------
        provider_id : str
            Provider node ID (hex x-only secp256k1 public key).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Provider descriptor and offer list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.discovery_runtime.runtime_get_provider_details(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.runtime_get_provider_details(provider_id, request_options=request_options)
        return _response.data


class AsyncDiscoveryRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDiscoveryRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDiscoveryRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDiscoveryRuntimeClient
        """
        return self._raw_client

    async def runtime_search(
        self,
        *,
        offer_kind: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Searches the configured marketplace. Requires `FROGLET_MARKETPLACE_URL` to be set. REST marketplaces are queried through `/v1/offers` and `/v1/providers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.search` deal flow.

        Parameters
        ----------
        offer_kind : typing.Optional[str]
            Filter by offer kind (e.g. `compute.execution.v1`).

        runtime : typing.Optional[str]
            Filter by execution runtime (e.g. `python`, `wasm`).

        limit : typing.Optional[int]
            Maximum number of results (default 20).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Search results (structure determined by marketplace).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_runtime.runtime_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_search(
            offer_kind=offer_kind, runtime=runtime, limit=limit, request_options=request_options
        )
        return _response.data

    async def runtime_get_provider_details(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Fetches descriptor and offer details for a specific provider through the configured marketplace. Requires `FROGLET_MARKETPLACE_URL`. REST marketplaces are queried through `/v1/providers/{provider_id}` and `/v1/offers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.provider` deal flow.

        Parameters
        ----------
        provider_id : str
            Provider node ID (hex x-only secp256k1 public key).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Provider descriptor and offer list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_runtime.runtime_get_provider_details(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_get_provider_details(provider_id, request_options=request_options)
        return _response.data
