

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a import Cont1A
from ..types.cont1a_cont2a import Cont1ACont2A
from ..types.cont1a_list2a_list import Cont1AList2AList
from ..types.cont1a_list4list import Cont1AList4List
from ..types.cont1a_list5list import Cont1AList5List
from ..types.cont1b_state import Cont1BState
from .raw_client import AsyncRawClient, RawClient


OMIT = typing.cast(typing.Any, ...)


class Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClient
        """
        return self._raw_client

    def getcont1a(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cont1A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1A
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(base_url="https://yourhost.com/path/to/api", )
        client..getcont1a(target='target', )
        """
        _response = self._raw_client.getcont1a(target, request_options=request_options)
        return _response.data

    def postcont1a(
        self,
        target: str,
        *,
        cont2a: typing.Optional[Cont1ACont2A] = OMIT,
        leaf1a: typing.Optional[str] = OMIT,
        list2a: typing.Optional[Cont1AList2AList] = OMIT,
        list4: typing.Optional[Cont1AList4List] = OMIT,
        list5: typing.Optional[Cont1AList5List] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        cont2a : typing.Optional[Cont1ACont2A]

        leaf1a : typing.Optional[str]
            Leaf inside Container 1a

        list2a : typing.Optional[Cont1AList2AList]

        list4 : typing.Optional[Cont1AList4List]

        list5 : typing.Optional[Cont1AList5List]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(base_url="https://yourhost.com/path/to/api", )
        client..postcont1a(target='target', )
        """
        _response = self._raw_client.postcont1a(
            target,
            cont2a=cont2a,
            leaf1a=leaf1a,
            list2a=list2a,
            list4=list4,
            list5=list5,
            request_options=request_options,
        )
        return _response.data

    def deletecont1a(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(base_url="https://yourhost.com/path/to/api", )
        client..deletecont1a(target='target', )
        """
        _response = self._raw_client.deletecont1a(target, request_options=request_options)
        return _response.data

    def getcont1b_state(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cont1BState:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BState
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(base_url="https://yourhost.com/path/to/api", )
        client..getcont1b_state(target='target', )
        """
        _response = self._raw_client.getcont1b_state(target, request_options=request_options)
        return _response.data


class AsyncClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClient
        """
        return self._raw_client

    async def getcont1a(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cont1A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1A
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(base_url="https://yourhost.com/path/to/api", )
        async def main() -> None:
            await client..getcont1a(target='target', )
        asyncio.run(main())
        """
        _response = await self._raw_client.getcont1a(target, request_options=request_options)
        return _response.data

    async def postcont1a(
        self,
        target: str,
        *,
        cont2a: typing.Optional[Cont1ACont2A] = OMIT,
        leaf1a: typing.Optional[str] = OMIT,
        list2a: typing.Optional[Cont1AList2AList] = OMIT,
        list4: typing.Optional[Cont1AList4List] = OMIT,
        list5: typing.Optional[Cont1AList5List] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        cont2a : typing.Optional[Cont1ACont2A]

        leaf1a : typing.Optional[str]
            Leaf inside Container 1a

        list2a : typing.Optional[Cont1AList2AList]

        list4 : typing.Optional[Cont1AList4List]

        list5 : typing.Optional[Cont1AList5List]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(base_url="https://yourhost.com/path/to/api", )
        async def main() -> None:
            await client..postcont1a(target='target', )
        asyncio.run(main())
        """
        _response = await self._raw_client.postcont1a(
            target,
            cont2a=cont2a,
            leaf1a=leaf1a,
            list2a=list2a,
            list4=list4,
            list5=list5,
            request_options=request_options,
        )
        return _response.data

    async def deletecont1a(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(base_url="https://yourhost.com/path/to/api", )
        async def main() -> None:
            await client..deletecont1a(target='target', )
        asyncio.run(main())
        """
        _response = await self._raw_client.deletecont1a(target, request_options=request_options)
        return _response.data

    async def getcont1b_state(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1BState:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1BState
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(base_url="https://yourhost.com/path/to/api", )
        async def main() -> None:
            await client..getcont1b_state(target='target', )
        asyncio.run(main())
        """
        _response = await self._raw_client.getcont1b_state(target, request_options=request_options)
        return _response.data
