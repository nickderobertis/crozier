

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.note import Note
from ..types.note_input_color import NoteInputColor
from ..types.success import Success
from .raw_client import AsyncRawNotesClient, RawNotesClient
from .types.get_api_notes_request_filter import GetApiNotesRequestFilter


OMIT = typing.cast(typing.Any, ...)


class NotesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotesClient
        """
        return self._raw_client

    def list_notes(
        self,
        *,
        filter: typing.Optional[GetApiNotesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        filter : typing.Optional[GetApiNotesRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Array of notes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notes.list_notes()
        """
        _response = self._raw_client.list_notes(filter=filter, request_options=request_options)
        return _response.data

    def create_a_note(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Created note

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notes.create_a_note()
        """
        _response = self._raw_client.create_a_note(
            id=id,
            title=title,
            content=content,
            color=color,
            pinned=pinned,
            archived=archived,
            trashed=trashed,
            checklist_mode=checklist_mode,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def get_a_note(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Note:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Note with tags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notes.get_a_note(
            id="id",
        )
        """
        _response = self._raw_client.get_a_note(id, request_options=request_options)
        return _response.data

    def permanently_delete_a_note(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notes.permanently_delete_a_note(
            id="id",
        )
        """
        _response = self._raw_client.permanently_delete_a_note(id, request_options=request_options)
        return _response.data

    def update_a_note(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Partial update — only include changed fields.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Updated note

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notes.update_a_note(
            id_="id",
        )
        """
        _response = self._raw_client.update_a_note(
            id_,
            id=id,
            title=title,
            content=content,
            color=color,
            pinned=pinned,
            archived=archived,
            trashed=trashed,
            checklist_mode=checklist_mode,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data


class AsyncNotesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotesClient
        """
        return self._raw_client

    async def list_notes(
        self,
        *,
        filter: typing.Optional[GetApiNotesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        filter : typing.Optional[GetApiNotesRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Array of notes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notes.list_notes()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_notes(filter=filter, request_options=request_options)
        return _response.data

    async def create_a_note(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Created note

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notes.create_a_note()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_note(
            id=id,
            title=title,
            content=content,
            color=color,
            pinned=pinned,
            archived=archived,
            trashed=trashed,
            checklist_mode=checklist_mode,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def get_a_note(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Note:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Note with tags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notes.get_a_note(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_note(id, request_options=request_options)
        return _response.data

    async def permanently_delete_a_note(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notes.permanently_delete_a_note(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.permanently_delete_a_note(id, request_options=request_options)
        return _response.data

    async def update_a_note(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Partial update — only include changed fields.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Updated note

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notes.update_a_note(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_note(
            id_,
            id=id,
            title=title,
            content=content,
            color=color,
            pinned=pinned,
            archived=archived,
            trashed=trashed,
            checklist_mode=checklist_mode,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data
