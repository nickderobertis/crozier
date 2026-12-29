

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.trash_response_dto import TrashResponseDto
from .raw_client import AsyncRawTrashClient, RawTrashClient


OMIT = typing.cast(typing.Any, ...)


class TrashClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTrashClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTrashClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTrashClient
        """
        return self._raw_client

    def empty_trash(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrashResponseDto:
        """
        Permanently delete all items in the trash.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.trash.empty_trash()
        """
        _response = self._raw_client.empty_trash(request_options=request_options)
        return _response.data

    def restore_trash(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrashResponseDto:
        """
        Restore all items in the trash.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.trash.restore_trash()
        """
        _response = self._raw_client.restore_trash(request_options=request_options)
        return _response.data

    def restore_assets(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> TrashResponseDto:
        """
        Restore specific assets from the trash.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.trash.restore_assets(
            ids=["ids"],
        )
        """
        _response = self._raw_client.restore_assets(ids=ids, request_options=request_options)
        return _response.data


class AsyncTrashClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTrashClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTrashClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTrashClient
        """
        return self._raw_client

    async def empty_trash(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrashResponseDto:
        """
        Permanently delete all items in the trash.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.trash.empty_trash()


        asyncio.run(main())
        """
        _response = await self._raw_client.empty_trash(request_options=request_options)
        return _response.data

    async def restore_trash(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrashResponseDto:
        """
        Restore all items in the trash.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.trash.restore_trash()


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_trash(request_options=request_options)
        return _response.data

    async def restore_assets(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> TrashResponseDto:
        """
        Restore specific assets from the trash.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrashResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.trash.restore_assets(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_assets(ids=ids, request_options=request_options)
        return _response.data
