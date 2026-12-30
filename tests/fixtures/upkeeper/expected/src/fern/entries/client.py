

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_detail_response import BaseDetailResponse
from ..types.json_dict_input import JsonDictInput
from ..types.log_entry_response import LogEntryResponse
from .raw_client import AsyncRawEntriesClient, RawEntriesClient
from .types.entries_get_log_entry_response import EntriesGetLogEntryResponse


OMIT = typing.cast(typing.Any, ...)


class EntriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEntriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEntriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEntriesClient
        """
        return self._raw_client

    def list_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LogEntryResponse]:
        """
        Endpoint to list all log entries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LogEntryResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.entries.list_log_entries()
        """
        _response = self._raw_client.list_log_entries(request_options=request_options)
        return _response.data

    def create_log_entry(
        self,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogEntryResponse:
        """
        Endpoint to create a new log entry.

        Parameters
        ----------
        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogEntryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.entries.create_log_entry(
            tracked_item_id=1,
            action="action",
            details={},
        )
        """
        _response = self._raw_client.create_log_entry(
            tracked_item_id=tracked_item_id,
            action=action,
            details=details,
            notes=notes,
            performed_at=performed_at,
            request_options=request_options,
        )
        return _response.data

    def get_log_entry(
        self,
        entry_id: int,
        *,
        extra: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EntriesGetLogEntryResponse:
        """
        Endpoint to get a log entry by ID, with optional extra data.

        Parameters
        ----------
        entry_id : int

        extra : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EntriesGetLogEntryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.entries.get_log_entry(
            entry_id=1,
        )
        """
        _response = self._raw_client.get_log_entry(entry_id, extra=extra, request_options=request_options)
        return _response.data

    def delete_log_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseDetailResponse:
        """
        Endpoint to delete a log entry.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseDetailResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.entries.delete_log_entry(
            entry_id=1,
        )
        """
        _response = self._raw_client.delete_log_entry(entry_id, request_options=request_options)
        return _response.data

    def update_log_entry(
        self,
        entry_id: int,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogEntryResponse:
        """
        Endpoint to update an existing log entry.

        Parameters
        ----------
        entry_id : int

        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogEntryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.entries.update_log_entry(
            entry_id=1,
            tracked_item_id=1,
            action="action",
            details={},
        )
        """
        _response = self._raw_client.update_log_entry(
            entry_id,
            tracked_item_id=tracked_item_id,
            action=action,
            details=details,
            notes=notes,
            performed_at=performed_at,
            request_options=request_options,
        )
        return _response.data


class AsyncEntriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEntriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEntriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEntriesClient
        """
        return self._raw_client

    async def list_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LogEntryResponse]:
        """
        Endpoint to list all log entries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LogEntryResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.entries.list_log_entries()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_log_entries(request_options=request_options)
        return _response.data

    async def create_log_entry(
        self,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogEntryResponse:
        """
        Endpoint to create a new log entry.

        Parameters
        ----------
        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogEntryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.entries.create_log_entry(
                tracked_item_id=1,
                action="action",
                details={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_log_entry(
            tracked_item_id=tracked_item_id,
            action=action,
            details=details,
            notes=notes,
            performed_at=performed_at,
            request_options=request_options,
        )
        return _response.data

    async def get_log_entry(
        self,
        entry_id: int,
        *,
        extra: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EntriesGetLogEntryResponse:
        """
        Endpoint to get a log entry by ID, with optional extra data.

        Parameters
        ----------
        entry_id : int

        extra : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EntriesGetLogEntryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.entries.get_log_entry(
                entry_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_entry(entry_id, extra=extra, request_options=request_options)
        return _response.data

    async def delete_log_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseDetailResponse:
        """
        Endpoint to delete a log entry.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseDetailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.entries.delete_log_entry(
                entry_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_log_entry(entry_id, request_options=request_options)
        return _response.data

    async def update_log_entry(
        self,
        entry_id: int,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogEntryResponse:
        """
        Endpoint to update an existing log entry.

        Parameters
        ----------
        entry_id : int

        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogEntryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.entries.update_log_entry(
                entry_id=1,
                tracked_item_id=1,
                action="action",
                details={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_log_entry(
            entry_id,
            tracked_item_id=tracked_item_id,
            action=action,
            details=details,
            notes=notes,
            performed_at=performed_at,
            request_options=request_options,
        )
        return _response.data
