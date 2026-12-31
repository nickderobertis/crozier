

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.note import Note
from ..types.note_count import NoteCount
from .raw_client import AsyncRawNotesClient, RawNotesClient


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

    def list(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.list(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    def create_note(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        body: str,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        body : str

        author : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.create_note(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            body="body",
        )
        """
        _response = self._raw_client.create_note(
            municipality_id, namespace, errand_id, body=body, author=author, request_options=request_options
        )
        return _response.data

    def read(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.read(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            note_id="noteId",
        )
        """
        _response = self._raw_client.read(
            municipality_id, namespace, errand_id, note_id, request_options=request_options
        )
        return _response.data

    def delete(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.delete(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            note_id="noteId",
        )
        """
        _response = self._raw_client.delete(
            municipality_id, namespace, errand_id, note_id, request_options=request_options
        )
        return _response.data

    def update(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        body: str,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        body : str

        modified_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.update(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            note_id="noteId",
            body="body",
        )
        """
        _response = self._raw_client.update(
            municipality_id,
            namespace,
            errand_id,
            note_id,
            body=body,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    def count(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NoteCount:
        """
        How many notes are attached to the errand. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NoteCount
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notes.count(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.count(municipality_id, namespace, errand_id, request_options=request_options)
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

    async def list(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.list(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    async def create_note(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        body: str,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        body : str

        author : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.create_note(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                body="body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_note(
            municipality_id, namespace, errand_id, body=body, author=author, request_options=request_options
        )
        return _response.data

    async def read(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.read(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                note_id="noteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read(
            municipality_id, namespace, errand_id, note_id, request_options=request_options
        )
        return _response.data

    async def delete(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.delete(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                note_id="noteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(
            municipality_id, namespace, errand_id, note_id, request_options=request_options
        )
        return _response.data

    async def update(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        note_id: str,
        *,
        body: str,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        note_id : str

        body : str

        modified_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.update(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                note_id="noteId",
                body="body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            municipality_id,
            namespace,
            errand_id,
            note_id,
            body=body,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    async def count(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NoteCount:
        """
        How many notes are attached to the errand. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NoteCount
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notes.count(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data
