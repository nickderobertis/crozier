

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a_list5 import Cont1AList5
from ..types.cont1a_list5list import Cont1AList5List
from .raw_client import AsyncRawCont1AList5Client, RawCont1AList5Client


OMIT = typing.cast(typing.Any, ...)


class Cont1AList5Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList5Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList5Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList5Client
        """
        return self._raw_client

    def get_cont1a_list5list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList5List:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList5List
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list5.get_cont1a_list5list(
            target="target",
        )
        """
        _response = self._raw_client.get_cont1a_list5list(target, request_options=request_options)
        return _response.data

    def get_cont1a_list5(
        self, target: str, key1: str, key2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList5:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1 : str
            key {key1}

        key2 : str
            key {key2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList5
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list5.get_cont1a_list5(
            target="target",
            key1="key1",
            key2="key2",
        )
        """
        _response = self._raw_client.get_cont1a_list5(target, key1, key2, request_options=request_options)
        return _response.data

    def post_cont1a_list5(
        self,
        target: str,
        key1_: str,
        key2_: str,
        *,
        key1: str,
        key2: int,
        leaf5a: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1_ : str
            key {key1}

        key2_ : str
            key {key2}

        key1 : str
            key1 of list 5 - string

        key2 : int
            key2 of list 5 - number

        leaf5a : typing.Optional[str]
            non key attribute of list 5 - string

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
        client.cont1a_list5.post_cont1a_list5(
            target="target",
            key1_="key1",
            key2_="key2",
            key1="key1",
            key2=1,
        )
        """
        _response = self._raw_client.post_cont1a_list5(
            target, key1_, key2_, key1=key1, key2=key2, leaf5a=leaf5a, request_options=request_options
        )
        return _response.data

    def delete_cont1a_list5(
        self, target: str, key1: str, key2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1 : str
            key {key1}

        key2 : str
            key {key2}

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
        client.cont1a_list5.delete_cont1a_list5(
            target="target",
            key1="key1",
            key2="key2",
        )
        """
        _response = self._raw_client.delete_cont1a_list5(target, key1, key2, request_options=request_options)
        return _response.data


class AsyncCont1AList5Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList5Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList5Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList5Client
        """
        return self._raw_client

    async def get_cont1a_list5list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList5List:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList5List
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list5.get_cont1a_list5list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list5list(target, request_options=request_options)
        return _response.data

    async def get_cont1a_list5(
        self, target: str, key1: str, key2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList5:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1 : str
            key {key1}

        key2 : str
            key {key2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList5
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list5.get_cont1a_list5(
                target="target",
                key1="key1",
                key2="key2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list5(target, key1, key2, request_options=request_options)
        return _response.data

    async def post_cont1a_list5(
        self,
        target: str,
        key1_: str,
        key2_: str,
        *,
        key1: str,
        key2: int,
        leaf5a: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1_ : str
            key {key1}

        key2_ : str
            key {key2}

        key1 : str
            key1 of list 5 - string

        key2 : int
            key2 of list 5 - number

        leaf5a : typing.Optional[str]
            non key attribute of list 5 - string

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
            await client.cont1a_list5.post_cont1a_list5(
                target="target",
                key1_="key1",
                key2_="key2",
                key1="key1",
                key2=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cont1a_list5(
            target, key1_, key2_, key1=key1, key2=key2, leaf5a=leaf5a, request_options=request_options
        )
        return _response.data

    async def delete_cont1a_list5(
        self, target: str, key1: str, key2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        key1 : str
            key {key1}

        key2 : str
            key {key2}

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
            await client.cont1a_list5.delete_cont1a_list5(
                target="target",
                key1="key1",
                key2="key2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cont1a_list5(target, key1, key2, request_options=request_options)
        return _response.data
