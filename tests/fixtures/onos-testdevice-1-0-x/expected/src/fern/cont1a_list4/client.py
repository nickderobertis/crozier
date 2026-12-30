

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a_list4 import Cont1AList4
from ..types.cont1a_list4list import Cont1AList4List
from ..types.cont1a_list4list4a_list import Cont1AList4List4AList
from .raw_client import AsyncRawCont1AList4Client, RawCont1AList4Client


OMIT = typing.cast(typing.Any, ...)


class Cont1AList4Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AList4Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AList4Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AList4Client
        """
        return self._raw_client

    def get_cont1a_list4list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList4List
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4.get_cont1a_list4list(
            target="target",
        )
        """
        _response = self._raw_client.get_cont1a_list4list(target, request_options=request_options)
        return _response.data

    def get_cont1a_list4(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4:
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
        Cont1AList4
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4.get_cont1a_list4(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_cont1a_list4(target, id, request_options=request_options)
        return _response.data

    def post_cont1a_list4(
        self,
        target: str,
        id_: str,
        *,
        id: str,
        leaf4b: typing.Optional[str] = OMIT,
        list4a: typing.Optional[Cont1AList4List4AList] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id_ : str
            key {id}

        id : str
            Link to list2a names

        leaf4b : typing.Optional[str]
            leaf 4a on list4a elements

        list4a : typing.Optional[Cont1AList4List4AList]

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
        client.cont1a_list4.post_cont1a_list4(
            target="target",
            id_="id",
            id="id",
        )
        """
        _response = self._raw_client.post_cont1a_list4(
            target, id_, id=id, leaf4b=leaf4b, list4a=list4a, request_options=request_options
        )
        return _response.data

    def delete_cont1a_list4(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a_list4.delete_cont1a_list4(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.delete_cont1a_list4(target, id, request_options=request_options)
        return _response.data


class AsyncCont1AList4Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AList4Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AList4Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AList4Client
        """
        return self._raw_client

    async def get_cont1a_list4list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4List:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1AList4List
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4.get_cont1a_list4list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4list(target, request_options=request_options)
        return _response.data

    async def get_cont1a_list4(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1AList4:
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
        Cont1AList4
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4.get_cont1a_list4(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_list4(target, id, request_options=request_options)
        return _response.data

    async def post_cont1a_list4(
        self,
        target: str,
        id_: str,
        *,
        id: str,
        leaf4b: typing.Optional[str] = OMIT,
        list4a: typing.Optional[Cont1AList4List4AList] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id_ : str
            key {id}

        id : str
            Link to list2a names

        leaf4b : typing.Optional[str]
            leaf 4a on list4a elements

        list4a : typing.Optional[Cont1AList4List4AList]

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
            await client.cont1a_list4.post_cont1a_list4(
                target="target",
                id_="id",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cont1a_list4(
            target, id_, id=id, leaf4b=leaf4b, list4a=list4a, request_options=request_options
        )
        return _response.data

    async def delete_cont1a_list4(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a_list4.delete_cont1a_list4(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cont1a_list4(target, id, request_options=request_options)
        return _response.data
