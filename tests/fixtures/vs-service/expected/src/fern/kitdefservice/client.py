

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.kitdef_v1list_kits_response import KitdefV1ListKitsResponse
from ..types.kitdef_v1rename_kit_response import KitdefV1RenameKitResponse
from .raw_client import AsyncRawKitdefserviceClient, RawKitdefserviceClient


OMIT = typing.cast(typing.Any, ...)


class KitdefserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKitdefserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKitdefserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKitdefserviceClient
        """
        return self._raw_client

    def listkits(self, *, request_options: typing.Optional[RequestOptions] = None) -> KitdefV1ListKitsResponse:
        """
        Returns all kits in one response — attr_snapshot is not exposed.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitdefV1ListKitsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.kitdefservice.listkits()
        """
        _response = self._raw_client.listkits(request_options=request_options)
        return _response.data

    def renamekit(
        self, code: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> KitdefV1RenameKitResponse:
        """
        NotFound when the kit was never captured by the game — vsservice does not
         insert. Only the title changes; code/items/created_at stay the game's.

         Errors:
           - INVALID_ARGUMENT (400): empty code or title
           - NOT_FOUND (404): kit was never captured
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : str
            Upsert key of the kit to rename.

        title : str
            New display title.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitdefV1RenameKitResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.kitdefservice.renamekit(
            code="code",
            title="title",
        )
        """
        _response = self._raw_client.renamekit(code, title=title, request_options=request_options)
        return _response.data


class AsyncKitdefserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKitdefserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKitdefserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKitdefserviceClient
        """
        return self._raw_client

    async def listkits(self, *, request_options: typing.Optional[RequestOptions] = None) -> KitdefV1ListKitsResponse:
        """
        Returns all kits in one response — attr_snapshot is not exposed.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitdefV1ListKitsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.kitdefservice.listkits()


        asyncio.run(main())
        """
        _response = await self._raw_client.listkits(request_options=request_options)
        return _response.data

    async def renamekit(
        self, code: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> KitdefV1RenameKitResponse:
        """
        NotFound when the kit was never captured by the game — vsservice does not
         insert. Only the title changes; code/items/created_at stay the game's.

         Errors:
           - INVALID_ARGUMENT (400): empty code or title
           - NOT_FOUND (404): kit was never captured
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : str
            Upsert key of the kit to rename.

        title : str
            New display title.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitdefV1RenameKitResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.kitdefservice.renamekit(
                code="code",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.renamekit(code, title=title, request_options=request_options)
        return _response.data
