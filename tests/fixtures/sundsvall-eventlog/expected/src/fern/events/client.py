

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event import Event
from ..types.event_type import EventType
from ..types.executing_user import ExecutingUser
from ..types.metadata import Metadata
from ..types.page_event import PageEvent
from .raw_client import AsyncRawEventsClient, RawEventsClient


OMIT = typing.cast(typing.Any, ...)


class EventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventsClient
        """
        return self._raw_client

    def get_events_for_log_key(
        self,
        municipality_id: str,
        log_key: str,
        *,
        filter: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageEvent:
        """
        Fetch log events for a specific logKey, with or without filtering the result

        Parameters
        ----------
        municipality_id : str
            Municipality id

        log_key : str
            Events stored under this UUID

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/springfilter#syntax)

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageEvent
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.get_events_for_log_key(
            municipality_id="municipalityId",
            log_key="f0882f1d-06bc-47fd-b017-1d8307f5ce95",
            filter="metadata.key:'userId' and metadata.value:'john123'",
        )
        """
        _response = self._raw_client.get_events_for_log_key(
            municipality_id, log_key, filter=filter, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    def create_event(
        self,
        municipality_id_: str,
        log_key_: str,
        *,
        type: EventType,
        message: str,
        owner: str,
        id: typing.Optional[str] = OMIT,
        log_key: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[str] = OMIT,
        request_group_id: typing.Optional[str] = OMIT,
        executing_user: typing.Optional[ExecutingUser] = OMIT,
        details: typing.Optional[str] = OMIT,
        municipality_id: typing.Optional[str] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        history_reference: typing.Optional[str] = OMIT,
        source_type: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a log event under logKey

        Parameters
        ----------
        municipality_id_ : str
            Municipality id

        log_key_ : str
            Event will be stored under this UUID. Used to separate data under a unique id.

        type : EventType

        message : str
            Event description

        owner : str
            Service that created event

        id : typing.Optional[str]
            Unique identifier for this event

        log_key : typing.Optional[str]
            Unique identifier

        sub_type : typing.Optional[str]
            Event sub type

        request_group_id : typing.Optional[str]
            Request group id, groups events originating from the same operation

        executing_user : typing.Optional[ExecutingUser]
            The user that executed the action that caused this event

        details : typing.Optional[str]
            Additional details about the event

        municipality_id : typing.Optional[str]
            Municipality ID

        expires : typing.Optional[dt.datetime]
            Date when event can be scheduled for delete. 'null' means never

        created : typing.Optional[dt.datetime]
            Timestamp when the event was created

        history_reference : typing.Optional[str]
            Historical external reference to an immutable snapshot of data

        source_type : typing.Optional[str]
            Source which the event refers to

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import EventType, FernApi

        client = FernApi()
        client.events.create_event(
            municipality_id_="municipalityId",
            log_key_="f0882f1d-06bc-47fd-b017-1d8307f5ce95",
            type=EventType.CREATE,
            message="Request saved in database",
            owner="SupportManagement",
        )
        """
        _response = self._raw_client.create_event(
            municipality_id_,
            log_key_,
            type=type,
            message=message,
            owner=owner,
            id=id,
            log_key=log_key,
            sub_type=sub_type,
            request_group_id=request_group_id,
            executing_user=executing_user,
            details=details,
            municipality_id=municipality_id,
            expires=expires,
            created=created,
            history_reference=history_reference,
            source_type=source_type,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_events(
        self,
        municipality_id: str,
        *,
        filter: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageEvent:
        """
        Fetch log events, with or without filtering the result

        Parameters
        ----------
        municipality_id : str
            Municipality id

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/springfilter#syntax)

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageEvent
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.get_events(
            municipality_id="municipalityId",
            filter="metadata.key:'userId' and metadata.value:'john123'",
        )
        """
        _response = self._raw_client.get_events(
            municipality_id, filter=filter, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    def get_event_by_id(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
        """
        Fetch a single log event by its unique id

        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Event id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.events.get_event_by_id(
            municipality_id="municipalityId",
            id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
        )
        """
        _response = self._raw_client.get_event_by_id(municipality_id, id, request_options=request_options)
        return _response.data


class AsyncEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventsClient
        """
        return self._raw_client

    async def get_events_for_log_key(
        self,
        municipality_id: str,
        log_key: str,
        *,
        filter: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageEvent:
        """
        Fetch log events for a specific logKey, with or without filtering the result

        Parameters
        ----------
        municipality_id : str
            Municipality id

        log_key : str
            Events stored under this UUID

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/springfilter#syntax)

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageEvent
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.get_events_for_log_key(
                municipality_id="municipalityId",
                log_key="f0882f1d-06bc-47fd-b017-1d8307f5ce95",
                filter="metadata.key:'userId' and metadata.value:'john123'",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_events_for_log_key(
            municipality_id, log_key, filter=filter, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    async def create_event(
        self,
        municipality_id_: str,
        log_key_: str,
        *,
        type: EventType,
        message: str,
        owner: str,
        id: typing.Optional[str] = OMIT,
        log_key: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[str] = OMIT,
        request_group_id: typing.Optional[str] = OMIT,
        executing_user: typing.Optional[ExecutingUser] = OMIT,
        details: typing.Optional[str] = OMIT,
        municipality_id: typing.Optional[str] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        history_reference: typing.Optional[str] = OMIT,
        source_type: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a log event under logKey

        Parameters
        ----------
        municipality_id_ : str
            Municipality id

        log_key_ : str
            Event will be stored under this UUID. Used to separate data under a unique id.

        type : EventType

        message : str
            Event description

        owner : str
            Service that created event

        id : typing.Optional[str]
            Unique identifier for this event

        log_key : typing.Optional[str]
            Unique identifier

        sub_type : typing.Optional[str]
            Event sub type

        request_group_id : typing.Optional[str]
            Request group id, groups events originating from the same operation

        executing_user : typing.Optional[ExecutingUser]
            The user that executed the action that caused this event

        details : typing.Optional[str]
            Additional details about the event

        municipality_id : typing.Optional[str]
            Municipality ID

        expires : typing.Optional[dt.datetime]
            Date when event can be scheduled for delete. 'null' means never

        created : typing.Optional[dt.datetime]
            Timestamp when the event was created

        history_reference : typing.Optional[str]
            Historical external reference to an immutable snapshot of data

        source_type : typing.Optional[str]
            Source which the event refers to

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EventType

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.create_event(
                municipality_id_="municipalityId",
                log_key_="f0882f1d-06bc-47fd-b017-1d8307f5ce95",
                type=EventType.CREATE,
                message="Request saved in database",
                owner="SupportManagement",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_event(
            municipality_id_,
            log_key_,
            type=type,
            message=message,
            owner=owner,
            id=id,
            log_key=log_key,
            sub_type=sub_type,
            request_group_id=request_group_id,
            executing_user=executing_user,
            details=details,
            municipality_id=municipality_id,
            expires=expires,
            created=created,
            history_reference=history_reference,
            source_type=source_type,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_events(
        self,
        municipality_id: str,
        *,
        filter: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageEvent:
        """
        Fetch log events, with or without filtering the result

        Parameters
        ----------
        municipality_id : str
            Municipality id

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/springfilter#syntax)

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageEvent
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.get_events(
                municipality_id="municipalityId",
                filter="metadata.key:'userId' and metadata.value:'john123'",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_events(
            municipality_id, filter=filter, page=page, size=size, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_event_by_id(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
        """
        Fetch a single log event by its unique id

        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Event id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.events.get_event_by_id(
                municipality_id="municipalityId",
                id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event_by_id(municipality_id, id, request_options=request_options)
        return _response.data
