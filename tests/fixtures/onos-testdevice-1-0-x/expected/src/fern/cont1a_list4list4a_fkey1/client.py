

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from .raw_client import AsyncRawCont1AList4List4AFkey1Client, RawCont1AList4List4AFkey1Client


class Cont1AList4List4AFkey1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList4List4AFkey1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList4List4AFkey1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList4List4AFkey1Client
        """
        return self._raw_client

    def get_cont1a_list4list4a_fkey1values_leafref(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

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
        client.cont1a_list4list4a_fkey1.get_cont1a_list4list4a_fkey1values_leafref(
            target="target",
            id="id",
            fkey1="fkey1",
            fkey2="fkey2",
        )
        """
        _response = self._raw_client.get_cont1a_list4list4a_fkey1values_leafref(
            target, id, fkey1, fkey2, request_options=request_options
        )
        return _response.data


class AsyncCont1AList4List4AFkey1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList4List4AFkey1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList4List4AFkey1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList4List4AFkey1Client
        """
        return self._raw_client

    async def get_cont1a_list4list4a_fkey1values_leafref(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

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
            await client.cont1a_list4list4a_fkey1.get_cont1a_list4list4a_fkey1values_leafref(
                target="target",
                id="id",
                fkey1="fkey1",
                fkey2="fkey2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4list4a_fkey1values_leafref(
            target, id, fkey1, fkey2, request_options=request_options
        )
        return _response.data
