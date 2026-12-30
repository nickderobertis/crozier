

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1b_state_list2b import Cont1BStateList2B
from ..types.cont1b_state_list2b_list import Cont1BStateList2BList
from .raw_client import AsyncRawCont1BStateList2BClient, RawCont1BStateList2BClient


class Cont1BStateList2BClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1BStateList2BClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1BStateList2BClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1BStateList2BClient
        """
        return self._raw_client

    def get_cont1b_state_list2b_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1BStateList2BList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BStateList2BList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1b_state_list2b.get_cont1b_state_list2b_list(
            target="target",
        )
        """
        _response = self._raw_client.get_cont1b_state_list2b_list(target, request_options=request_options)
        return _response.data

    def get_cont1b_state_list2b(
        self, target: str, index: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1BStateList2B:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        index : str
            key {index}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BStateList2B
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1b_state_list2b.get_cont1b_state_list2b(
            target="target",
            index="index",
        )
        """
        _response = self._raw_client.get_cont1b_state_list2b(target, index, request_options=request_options)
        return _response.data


class AsyncCont1BStateList2BClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1BStateList2BClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1BStateList2BClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1BStateList2BClient
        """
        return self._raw_client

    async def get_cont1b_state_list2b_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1BStateList2BList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BStateList2BList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1b_state_list2b.get_cont1b_state_list2b_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1b_state_list2b_list(target, request_options=request_options)
        return _response.data

    async def get_cont1b_state_list2b(
        self, target: str, index: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1BStateList2B:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        index : str
            key {index}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BStateList2B
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1b_state_list2b.get_cont1b_state_list2b(
                target="target",
                index="index",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1b_state_list2b(target, index, request_options=request_options)
        return _response.data
