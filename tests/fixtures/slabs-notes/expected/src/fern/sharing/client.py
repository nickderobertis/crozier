

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.shared_note_data import SharedNoteData
from .raw_client import AsyncRawSharingClient, RawSharingClient
from .types.get_api_shared_token_attachment_attachment_id_request_thumb import (
    GetApiSharedTokenAttachmentAttachmentIdRequestThumb,
)
from .types.post_api_notes_id_share_response import PostApiNotesIdShareResponse


class SharingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharingClient
        """
        return self._raw_client

    def create_a_public_share_link(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiNotesIdShareResponse:
        """
        Owner-only. Creates a public share URL for the note. Idempotent — returns existing token if already shared.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiNotesIdShareResponse
            Share link created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sharing.create_a_public_share_link(
            id="id",
        )
        """
        _response = self._raw_client.create_a_public_share_link(id, request_options=request_options)
        return _response.data

    def revoke_a_public_share_link(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Owner-only. Removes the public share link for the note.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sharing.revoke_a_public_share_link(
            id="id",
        )
        """
        _response = self._raw_client.revoke_a_public_share_link(id, request_options=request_options)
        return _response.data

    def get_a_shared_note_public(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedNoteData:
        """
        No authentication required. Returns the note content for a valid share token. Rate limited to 60 requests per minute per IP.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedNoteData
            Shared note data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sharing.get_a_shared_note_public(
            token="token",
        )
        """
        _response = self._raw_client.get_a_shared_note_public(token, request_options=request_options)
        return _response.data

    def get_an_attachment_from_a_shared_note_public(
        self,
        token: str,
        attachment_id: str,
        *,
        thumb: typing.Optional[GetApiSharedTokenAttachmentAttachmentIdRequestThumb] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        No authentication required. Serves image binary for an attachment belonging to the shared note. Rate limited.

        Parameters
        ----------
        token : str

        attachment_id : str

        thumb : typing.Optional[GetApiSharedTokenAttachmentAttachmentIdRequestThumb]
            Set to '1' to get the thumbnail version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Image binary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sharing.get_an_attachment_from_a_shared_note_public(
            token="token",
            attachment_id="attachmentId",
        )
        """
        with self._raw_client.get_an_attachment_from_a_shared_note_public(
            token, attachment_id, thumb=thumb, request_options=request_options
        ) as r:
            yield from r.data


class AsyncSharingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharingClient
        """
        return self._raw_client

    async def create_a_public_share_link(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiNotesIdShareResponse:
        """
        Owner-only. Creates a public share URL for the note. Idempotent — returns existing token if already shared.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiNotesIdShareResponse
            Share link created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sharing.create_a_public_share_link(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_public_share_link(id, request_options=request_options)
        return _response.data

    async def revoke_a_public_share_link(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Owner-only. Removes the public share link for the note.

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sharing.revoke_a_public_share_link(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_a_public_share_link(id, request_options=request_options)
        return _response.data

    async def get_a_shared_note_public(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedNoteData:
        """
        No authentication required. Returns the note content for a valid share token. Rate limited to 60 requests per minute per IP.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedNoteData
            Shared note data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sharing.get_a_shared_note_public(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_shared_note_public(token, request_options=request_options)
        return _response.data

    async def get_an_attachment_from_a_shared_note_public(
        self,
        token: str,
        attachment_id: str,
        *,
        thumb: typing.Optional[GetApiSharedTokenAttachmentAttachmentIdRequestThumb] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        No authentication required. Serves image binary for an attachment belonging to the shared note. Rate limited.

        Parameters
        ----------
        token : str

        attachment_id : str

        thumb : typing.Optional[GetApiSharedTokenAttachmentAttachmentIdRequestThumb]
            Set to '1' to get the thumbnail version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Image binary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sharing.get_an_attachment_from_a_shared_note_public(
                token="token",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_an_attachment_from_a_shared_note_public(
            token, attachment_id, thumb=thumb, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk
