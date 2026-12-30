

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a_list4list4a import Cont1AList4List4A
from ..types.cont1a_list4list4a_list import Cont1AList4List4AList
from .raw_client import AsyncRawCont1AList4List4AClient, RawCont1AList4List4AClient


OMIT = typing.cast(typing.Any, ...)


class Cont1AList4List4AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList4List4AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList4List4AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList4List4AClient
        """
        return self._raw_client

    def get_cont1a_list4list4a_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List4AList:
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
        Cont1AList4List4AList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4list4a.get_cont1a_list4list4a_list(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_cont1a_list4list4a_list(target, id, request_options=request_options)
        return _response.data

    def get_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List4A:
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
        Cont1AList4List4A
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4list4a.get_cont1a_list4list4a(
            target="target",
            id="id",
            fkey1="fkey1",
            fkey2="fkey2",
        )
        """
        _response = self._raw_client.get_cont1a_list4list4a(target, id, fkey1, fkey2, request_options=request_options)
        return _response.data

    def post_cont1a_list4list4a(
        self,
        target: str,
        id: str,
        fkey1_: str,
        fkey2_: str,
        *,
        fkey1: str,
        fkey2: int,
        displayname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1_ : str
            key {fkey1}

        fkey2_ : str
            key {fkey2}

        fkey1 : str
            foreign key 1 - ref to list5a/key1

        fkey2 : int
            foreign key 2 - ref to list5a/key2

        displayname : typing.Optional[str]
            an optional display name attribute with 2 different length ranges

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
        client.cont1a_list4list4a.post_cont1a_list4list4a(
            target="target",
            id="id",
            fkey1_="fkey1",
            fkey2_="fkey2",
            fkey1="fkey1",
            fkey2=1,
        )
        """
        _response = self._raw_client.post_cont1a_list4list4a(
            target,
            id,
            fkey1_,
            fkey2_,
            fkey1=fkey1,
            fkey2=fkey2,
            displayname=displayname,
            request_options=request_options,
        )
        return _response.data

    def delete_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4list4a.delete_cont1a_list4list4a(
            target="target",
            id="id",
            fkey1="fkey1",
            fkey2="fkey2",
        )
        """
        _response = self._raw_client.delete_cont1a_list4list4a(
            target, id, fkey1, fkey2, request_options=request_options
        )
        return _response.data


class AsyncCont1AList4List4AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList4List4AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList4List4AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList4List4AClient
        """
        return self._raw_client

    async def get_cont1a_list4list4a_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List4AList:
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
        Cont1AList4List4AList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4list4a.get_cont1a_list4list4a_list(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4list4a_list(target, id, request_options=request_options)
        return _response.data

    async def get_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List4A:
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
        Cont1AList4List4A
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4list4a.get_cont1a_list4list4a(
                target="target",
                id="id",
                fkey1="fkey1",
                fkey2="fkey2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4list4a(
            target, id, fkey1, fkey2, request_options=request_options
        )
        return _response.data

    async def post_cont1a_list4list4a(
        self,
        target: str,
        id: str,
        fkey1_: str,
        fkey2_: str,
        *,
        fkey1: str,
        fkey2: int,
        displayname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1_ : str
            key {fkey1}

        fkey2_ : str
            key {fkey2}

        fkey1 : str
            foreign key 1 - ref to list5a/key1

        fkey2 : int
            foreign key 2 - ref to list5a/key2

        displayname : typing.Optional[str]
            an optional display name attribute with 2 different length ranges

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
            await client.cont1a_list4list4a.post_cont1a_list4list4a(
                target="target",
                id="id",
                fkey1_="fkey1",
                fkey2_="fkey2",
                fkey1="fkey1",
                fkey2=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cont1a_list4list4a(
            target,
            id,
            fkey1_,
            fkey2_,
            fkey1=fkey1,
            fkey2=fkey2,
            displayname=displayname,
            request_options=request_options,
        )
        return _response.data

    async def delete_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4list4a.delete_cont1a_list4list4a(
                target="target",
                id="id",
                fkey1="fkey1",
                fkey2="fkey2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cont1a_list4list4a(
            target, id, fkey1, fkey2, request_options=request_options
        )
        return _response.data
