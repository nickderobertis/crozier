

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from .raw_client import AsyncRawList1ANameClient, RawList1ANameClient


class List1ANameClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawList1ANameClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawList1ANameClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawList1ANameClient
        """
        return self._raw_client

    def get_list1a_name_values_leafref(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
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
        LeafRefOptions
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list1a_name.get_list1a_name_values_leafref(
            target="target",
            list_id="list-id",
        )
        """
        _response = self._raw_client.get_list1a_name_values_leafref(target, list_id, request_options=request_options)
        return _response.data


class AsyncList1ANameClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawList1ANameClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawList1ANameClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawList1ANameClient
        """
        return self._raw_client

    async def get_list1a_name_values_leafref(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeafRefOptions:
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
            await client.list1a_name.get_list1a_name_values_leafref(
                target="target",
                list_id="list-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list1a_name_values_leafref(
            target, list_id, request_options=request_options
        )
        return _response.data
