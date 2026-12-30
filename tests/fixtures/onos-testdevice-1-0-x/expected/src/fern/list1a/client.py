

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.list1a import List1A
from ..types.list1a_list import List1AList
from .raw_client import AsyncRawList1AClient, RawList1AClient


OMIT = typing.cast(typing.Any, ...)


class List1AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawList1AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawList1AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawList1AClient
        """
        return self._raw_client

    def get_list1a_list(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> List1AList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List1AList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list1a.get_list1a_list(
            target="target",
        )
        """
        _response = self._raw_client.get_list1a_list(target, request_options=request_options)
        return _response.data

    def get_list1a(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> List1A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List1A
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list1a.get_list1a(
            target="target",
            list_id="list-id",
        )
        """
        _response = self._raw_client.get_list1a(target, list_id, request_options=request_options)
        return _response.data

    def post_list1a(
        self,
        target: str,
        list_id_: str,
        *,
        list_id: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id_ : str
            key {list-id}

        list_id : str
            unique identifier for the list1a

        name : typing.Optional[str]
            reference to the name entry in list2a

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
        client.list1a.post_list1a(
            target="target",
            list_id_="list-id",
            list_id="list-id",
        )
        """
        _response = self._raw_client.post_list1a(
            target, list_id_, list_id=list_id, name=name, request_options=request_options
        )
        return _response.data

    def delete_list1a(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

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
        client.list1a.delete_list1a(
            target="target",
            list_id="list-id",
        )
        """
        _response = self._raw_client.delete_list1a(target, list_id, request_options=request_options)
        return _response.data


class AsyncList1AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawList1AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawList1AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawList1AClient
        """
        return self._raw_client

    async def get_list1a_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> List1AList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List1AList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list1a.get_list1a_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list1a_list(target, request_options=request_options)
        return _response.data

    async def get_list1a(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> List1A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List1A
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list1a.get_list1a(
                target="target",
                list_id="list-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list1a(target, list_id, request_options=request_options)
        return _response.data

    async def post_list1a(
        self,
        target: str,
        list_id_: str,
        *,
        list_id: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id_ : str
            key {list-id}

        list_id : str
            unique identifier for the list1a

        name : typing.Optional[str]
            reference to the name entry in list2a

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
            await client.list1a.post_list1a(
                target="target",
                list_id_="list-id",
                list_id="list-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_list1a(
            target, list_id_, list_id=list_id, name=name, request_options=request_options
        )
        return _response.data

    async def delete_list1a(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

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
            await client.list1a.delete_list1a(
                target="target",
                list_id="list-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_list1a(target, list_id, request_options=request_options)
        return _response.data
