

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.family_tree_response import FamilyTreeResponse
from .raw_client import AsyncRawSystemsClient, RawSystemsClient


class SystemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemsClient
        """
        return self._raw_client

    def get_family_tree(
        self,
        *,
        start_id: typing.Optional[str] = None,
        depth: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilyTreeResponse:
        """
        Parameters
        ----------
        start_id : typing.Optional[str]

        depth : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilyTreeResponse
            Family tree

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.systems.get_family_tree()
        """
        _response = self._raw_client.get_family_tree(start_id=start_id, depth=depth, request_options=request_options)
        return _response.data


class AsyncSystemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemsClient
        """
        return self._raw_client

    async def get_family_tree(
        self,
        *,
        start_id: typing.Optional[str] = None,
        depth: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilyTreeResponse:
        """
        Parameters
        ----------
        start_id : typing.Optional[str]

        depth : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilyTreeResponse
            Family tree

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.systems.get_family_tree()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_family_tree(
            start_id=start_id, depth=depth, request_options=request_options
        )
        return _response.data
