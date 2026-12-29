

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from .raw_client import AsyncRawCont1AList4IdClient, RawCont1AList4IdClient


class Cont1AList4IdClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList4IdClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList4IdClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList4IdClient
        """
        return self._raw_client

    def get_cont1a_list4id_values_leafref(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4id.get_cont1a_list4id_values_leafref(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_cont1a_list4id_values_leafref(target, id, request_options=request_options)
        return _response.data


class AsyncCont1AList4IdClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList4IdClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList4IdClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList4IdClient
        """
        return self._raw_client

    async def get_cont1a_list4id_values_leafref(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeafRefOptions
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4id.get_cont1a_list4id_values_leafref(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4id_values_leafref(
            target, id, request_options=request_options
        )
        return _response.data
