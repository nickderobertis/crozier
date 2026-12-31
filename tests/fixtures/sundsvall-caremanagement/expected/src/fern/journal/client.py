

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.journal_entry import JournalEntry
from ..types.journal_entry_metadata import JournalEntryMetadata
from .raw_client import AsyncRawJournalClient, RawJournalClient


OMIT = typing.cast(typing.Any, ...)


class JournalClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJournalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJournalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJournalClient
        """
        return self._raw_client

    def list2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[JournalEntry]:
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
        typing.List[JournalEntry]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.journal.list2(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list2(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    def create_journal_entry(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: str,
        heading: str,
        entry_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : str
            Journal entry type (Lifecare 'Typ'/Journaltyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        entry_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the journal entry; optional

        created_by : typing.Optional[str]
            User id of the author (Lifecare 'Upprättad av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.journal.create_journal_entry(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            type="Journalfört meddelande",
            heading="Journalfört meddelande: 2025-05-30 Info",
            entry_date_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.create_journal_entry(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            heading=heading,
            entry_date_time=entry_date_time,
            text=text,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def lock(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        locked_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        locked_by : typing.Optional[str]
            User id of whoever locks the entry; optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.journal.lock(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            journal_entry_id="journalEntryId",
        )
        """
        _response = self._raw_client.lock(
            municipality_id,
            namespace,
            errand_id,
            journal_entry_id,
            locked_by=locked_by,
            request_options=request_options,
        )
        return _response.data

    def read1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.journal.read1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            journal_entry_id="journalEntryId",
        )
        """
        _response = self._raw_client.read1(
            municipality_id, namespace, errand_id, journal_entry_id, request_options=request_options
        )
        return _response.data

    def delete1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.journal.delete1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            journal_entry_id="journalEntryId",
        )
        """
        _response = self._raw_client.delete1(
            municipality_id, namespace, errand_id, journal_entry_id, request_options=request_options
        )
        return _response.data

    def update1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        type: str,
        heading: str,
        entry_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        type : str
            Journal entry type (Lifecare 'Typ'/Journaltyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        entry_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the journal entry; optional

        modified_by : typing.Optional[str]
            User id of the editor (Lifecare 'Ändrat av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.journal.update1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            journal_entry_id="journalEntryId",
            type="Journalfört meddelande",
            heading="Journalfört meddelande: 2025-05-30 Info",
            entry_date_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.update1(
            municipality_id,
            namespace,
            errand_id,
            journal_entry_id,
            type=type,
            heading=heading,
            entry_date_time=entry_date_time,
            text=text,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    def metadata(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JournalEntryMetadata:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntryMetadata
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.journal.metadata(
            municipality_id="municipalityId",
            namespace="namespace",
        )
        """
        _response = self._raw_client.metadata(municipality_id, namespace, request_options=request_options)
        return _response.data


class AsyncJournalClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJournalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJournalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJournalClient
        """
        return self._raw_client

    async def list2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[JournalEntry]:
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
        typing.List[JournalEntry]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.list2(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list2(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    async def create_journal_entry(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: str,
        heading: str,
        entry_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : str
            Journal entry type (Lifecare 'Typ'/Journaltyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        entry_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the journal entry; optional

        created_by : typing.Optional[str]
            User id of the author (Lifecare 'Upprättad av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.create_journal_entry(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                type="Journalfört meddelande",
                heading="Journalfört meddelande: 2025-05-30 Info",
                entry_date_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_journal_entry(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            heading=heading,
            entry_date_time=entry_date_time,
            text=text,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def lock(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        locked_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        locked_by : typing.Optional[str]
            User id of whoever locks the entry; optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.lock(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                journal_entry_id="journalEntryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lock(
            municipality_id,
            namespace,
            errand_id,
            journal_entry_id,
            locked_by=locked_by,
            request_options=request_options,
        )
        return _response.data

    async def read1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.read1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                journal_entry_id="journalEntryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read1(
            municipality_id, namespace, errand_id, journal_entry_id, request_options=request_options
        )
        return _response.data

    async def delete1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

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
            await client.journal.delete1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                journal_entry_id="journalEntryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete1(
            municipality_id, namespace, errand_id, journal_entry_id, request_options=request_options
        )
        return _response.data

    async def update1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        journal_entry_id: str,
        *,
        type: str,
        heading: str,
        entry_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JournalEntry:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        journal_entry_id : str

        type : str
            Journal entry type (Lifecare 'Typ'/Journaltyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        entry_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the journal entry; optional

        modified_by : typing.Optional[str]
            User id of the editor (Lifecare 'Ändrat av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntry
            Successful Operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.update1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                journal_entry_id="journalEntryId",
                type="Journalfört meddelande",
                heading="Journalfört meddelande: 2025-05-30 Info",
                entry_date_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update1(
            municipality_id,
            namespace,
            errand_id,
            journal_entry_id,
            type=type,
            heading=heading,
            entry_date_time=entry_date_time,
            text=text,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    async def metadata(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JournalEntryMetadata:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JournalEntryMetadata
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.journal.metadata(
                municipality_id="municipalityId",
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.metadata(municipality_id, namespace, request_options=request_options)
        return _response.data
