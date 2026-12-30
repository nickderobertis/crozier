

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a_list2a import Cont1AList2A
from ..types.cont1a_list2a_list import Cont1AList2AList
from .raw_client import AsyncRawCont1AList2AClient, RawCont1AList2AClient


OMIT = typing.cast(typing.Any, ...)


class Cont1AList2AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList2AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList2AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList2AClient
        """
        return self._raw_client

    def get_cont1a_list2a_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList2AList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList2AList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list2a.get_cont1a_list2a_list(
            target="target",
        )
        """
        _response = self._raw_client.get_cont1a_list2a_list(target, request_options=request_options)
        return _response.data

    def get_cont1a_list2a(
        self, target: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList2A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name : str
            key {name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList2A
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list2a.get_cont1a_list2a(
            target="target",
            name="name",
        )
        """
        _response = self._raw_client.get_cont1a_list2a(target, name, request_options=request_options)
        return _response.data

    def post_cont1a_list2a(
        self,
        target: str,
        name_: str,
        *,
        name: str,
        range_min: int,
        range_max: typing.Optional[int] = OMIT,
        ref2d: typing.Optional[int] = OMIT,
        tx_power: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name_ : str
            key {name}

        name : str
            The list is keyed by name

        range_min : int
            A simple range to test rules in YANG. Min must be <= max

        range_max : typing.Optional[int]
            A max value for the range

        ref2d : typing.Optional[int]
            A reference to leaf2d in the 2a container

        tx_power : typing.Optional[int]
            Transmit power

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list2a.post_cont1a_list2a(
            target="target",
            name_="name",
            name="name",
            range_min=1,
        )
        """
        _response = self._raw_client.post_cont1a_list2a(
            target,
            name_,
            name=name,
            range_min=range_min,
            range_max=range_max,
            ref2d=ref2d,
            tx_power=tx_power,
            request_options=request_options,
        )
        return _response.data

    def delete_cont1a_list2a(
        self, target: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name : str
            key {name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list2a.delete_cont1a_list2a(
            target="target",
            name="name",
        )
        """
        _response = self._raw_client.delete_cont1a_list2a(target, name, request_options=request_options)
        return _response.data


class AsyncCont1AList2AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList2AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList2AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList2AClient
        """
        return self._raw_client

    async def get_cont1a_list2a_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList2AList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList2AList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list2a.get_cont1a_list2a_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list2a_list(target, request_options=request_options)
        return _response.data

    async def get_cont1a_list2a(
        self, target: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList2A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name : str
            key {name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList2A
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list2a.get_cont1a_list2a(
                target="target",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list2a(target, name, request_options=request_options)
        return _response.data

    async def post_cont1a_list2a(
        self,
        target: str,
        name_: str,
        *,
        name: str,
        range_min: int,
        range_max: typing.Optional[int] = OMIT,
        ref2d: typing.Optional[int] = OMIT,
        tx_power: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name_ : str
            key {name}

        name : str
            The list is keyed by name

        range_min : int
            A simple range to test rules in YANG. Min must be <= max

        range_max : typing.Optional[int]
            A max value for the range

        ref2d : typing.Optional[int]
            A reference to leaf2d in the 2a container

        tx_power : typing.Optional[int]
            Transmit power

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list2a.post_cont1a_list2a(
                target="target",
                name_="name",
                name="name",
                range_min=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cont1a_list2a(
            target,
            name_,
            name=name,
            range_min=range_min,
            range_max=range_max,
            ref2d=ref2d,
            tx_power=tx_power,
            request_options=request_options,
        )
        return _response.data

    async def delete_cont1a_list2a(
        self, target: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        name : str
            key {name}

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list2a.delete_cont1a_list2a(
                target="target",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cont1a_list2a(target, name, request_options=request_options)
        return _response.data
