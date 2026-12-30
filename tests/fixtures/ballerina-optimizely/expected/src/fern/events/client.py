

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_event import CustomEvent
from ..types.custom_event_event_type import CustomEventEventType
from ..types.event import Event
from ..types.event_categories import EventCategories
from ..types.in_page_event import InPageEvent
from ..types.in_page_event_config import InPageEventConfig
from ..types.in_page_event_event_type import InPageEventEventType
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

    def list_events(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Event]:
        """
        Get all Events for a Project. This endpoint lists all types of Events including Pageview Events which are stored as Pages. You can also get Goal objects from Optimizely Classic by setting the include_classic parameter to true.

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Events for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        include_classic : typing.Optional[bool]
            Whether or not to include classic Events in the list of Events. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Event]
            List of Events for the supplied Project ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.list_events(
            project_id=1,
        )
        """
        _response = self._raw_client.list_events(
            project_id=project_id,
            per_page=per_page,
            page=page,
            include_classic=include_classic,
            request_options=request_options,
        )
        return _response.data

    def get_event(
        self,
        event_id: int,
        *,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Get Event by ID

        Parameters
        ----------
        event_id : int
            The Event ID of the Event you want to get

        include_classic : typing.Optional[bool]
            Whether or not to return a classic Event if the specified event_id belongs to a classic Event. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Return Event specified by ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.get_event(
            event_id=1,
        )
        """
        _response = self._raw_client.get_event(
            event_id, include_classic=include_classic, request_options=request_options
        )
        return _response.data

    def create_in_page_event(
        self,
        page_id_: int,
        *,
        event_type: InPageEventEventType,
        name: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InPageEvent:
        """
        Create an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_ : int
            The Page ID of the Page you want to create an In-Page Event for

        event_type : InPageEventEventType
            The type of this Event

        name : str
            A human readable name for this Event

        archived : typing.Optional[bool]
            Whether or not this Event is archived

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, the Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InPageEvent
            Return the created In-Page event

        Examples
        --------
        from fern import FernApi, InPageEventEventType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.create_in_page_event(
            page_id_=1,
            event_type=InPageEventEventType.CLICK,
            name="Add to Cart",
        )
        """
        _response = self._raw_client.create_in_page_event(
            page_id_,
            event_type=event_type,
            name=name,
            archived=archived,
            category=category,
            config=config,
            created=created,
            description=description,
            id=id,
            is_classic=is_classic,
            is_editable=is_editable,
            key=key,
            page_id=page_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def delete_in_page_event(
        self, page_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an In-Page Event

        Parameters
        ----------
        page_id : int
            The Page ID of the In-Page Event you want to delete

        event_id : int
            The In-Page Event ID of the In-Page Event you want to delete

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
        client.events.delete_in_page_event(
            page_id=1,
            event_id=1,
        )
        """
        _response = self._raw_client.delete_in_page_event(page_id, event_id, request_options=request_options)
        return _response.data

    def update_in_page_event(
        self,
        page_id_path_param: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InPageEvent:
        """
        Update an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_path_param : int
            The Page ID of the In-Page Event you want to change

        event_id : int
            The In-Page Event ID of the In-Page Event you want to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InPageEvent
            Successfully updated the In-Page event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.update_in_page_event(
            page_id_path_param=1,
            event_id=1,
        )
        """
        _response = self._raw_client.update_in_page_event(
            page_id_path_param,
            event_id,
            archived=archived,
            category=category,
            config=config,
            description=description,
            key=key,
            name=name,
            page_id=page_id,
            request_options=request_options,
        )
        return _response.data

    def create_custom_event(
        self,
        project_id_: int,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        event_type: typing.Optional[CustomEventEventType] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEvent:
        """
        Create a Custom Event in a provided Project

        Parameters
        ----------
        project_id_ : int
            The Project ID of the Project you want to create an Custom Event in

        key : str
            Unique string identifier for this Event within the Project

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        event_type : typing.Optional[CustomEventEventType]
            The type of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, this Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        name : typing.Optional[str]
            A human readable name for this Event. If unspecified, defaults to the key

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEvent
            Return the created Custom Event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.create_custom_event(
            project_id_=1,
            key="loaded_new_app",
        )
        """
        _response = self._raw_client.create_custom_event(
            project_id_,
            key=key,
            archived=archived,
            category=category,
            created=created,
            description=description,
            event_type=event_type,
            id=id,
            is_classic=is_classic,
            is_editable=is_editable,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def delete_custom_event(
        self, project_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to delete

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
        client.events.delete_custom_event(
            project_id=1,
            event_id=1,
        )
        """
        _response = self._raw_client.delete_custom_event(project_id, event_id, request_options=request_options)
        return _response.data

    def update_custom_event(
        self,
        project_id: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEvent:
        """
        Update a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEvent
            Return the updated Event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.update_custom_event(
            project_id=1,
            event_id=1,
        )
        """
        _response = self._raw_client.update_custom_event(
            project_id,
            event_id,
            archived=archived,
            category=category,
            description=description,
            key=key,
            name=name,
            request_options=request_options,
        )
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

    async def list_events(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Event]:
        """
        Get all Events for a Project. This endpoint lists all types of Events including Pageview Events which are stored as Pages. You can also get Goal objects from Optimizely Classic by setting the include_classic parameter to true.

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Events for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        include_classic : typing.Optional[bool]
            Whether or not to include classic Events in the list of Events. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Event]
            List of Events for the supplied Project ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.list_events(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_events(
            project_id=project_id,
            per_page=per_page,
            page=page,
            include_classic=include_classic,
            request_options=request_options,
        )
        return _response.data

    async def get_event(
        self,
        event_id: int,
        *,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Event:
        """
        Get Event by ID

        Parameters
        ----------
        event_id : int
            The Event ID of the Event you want to get

        include_classic : typing.Optional[bool]
            Whether or not to return a classic Event if the specified event_id belongs to a classic Event. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            Return Event specified by ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.get_event(
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event(
            event_id, include_classic=include_classic, request_options=request_options
        )
        return _response.data

    async def create_in_page_event(
        self,
        page_id_: int,
        *,
        event_type: InPageEventEventType,
        name: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InPageEvent:
        """
        Create an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_ : int
            The Page ID of the Page you want to create an In-Page Event for

        event_type : InPageEventEventType
            The type of this Event

        name : str
            A human readable name for this Event

        archived : typing.Optional[bool]
            Whether or not this Event is archived

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, the Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InPageEvent
            Return the created In-Page event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, InPageEventEventType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.create_in_page_event(
                page_id_=1,
                event_type=InPageEventEventType.CLICK,
                name="Add to Cart",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_in_page_event(
            page_id_,
            event_type=event_type,
            name=name,
            archived=archived,
            category=category,
            config=config,
            created=created,
            description=description,
            id=id,
            is_classic=is_classic,
            is_editable=is_editable,
            key=key,
            page_id=page_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_in_page_event(
        self, page_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an In-Page Event

        Parameters
        ----------
        page_id : int
            The Page ID of the In-Page Event you want to delete

        event_id : int
            The In-Page Event ID of the In-Page Event you want to delete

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
            await client.events.delete_in_page_event(
                page_id=1,
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_in_page_event(page_id, event_id, request_options=request_options)
        return _response.data

    async def update_in_page_event(
        self,
        page_id_path_param: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InPageEvent:
        """
        Update an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_path_param : int
            The Page ID of the In-Page Event you want to change

        event_id : int
            The In-Page Event ID of the In-Page Event you want to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InPageEvent
            Successfully updated the In-Page event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.update_in_page_event(
                page_id_path_param=1,
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_in_page_event(
            page_id_path_param,
            event_id,
            archived=archived,
            category=category,
            config=config,
            description=description,
            key=key,
            name=name,
            page_id=page_id,
            request_options=request_options,
        )
        return _response.data

    async def create_custom_event(
        self,
        project_id_: int,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        event_type: typing.Optional[CustomEventEventType] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEvent:
        """
        Create a Custom Event in a provided Project

        Parameters
        ----------
        project_id_ : int
            The Project ID of the Project you want to create an Custom Event in

        key : str
            Unique string identifier for this Event within the Project

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        event_type : typing.Optional[CustomEventEventType]
            The type of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, this Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        name : typing.Optional[str]
            A human readable name for this Event. If unspecified, defaults to the key

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEvent
            Return the created Custom Event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.create_custom_event(
                project_id_=1,
                key="loaded_new_app",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_custom_event(
            project_id_,
            key=key,
            archived=archived,
            category=category,
            created=created,
            description=description,
            event_type=event_type,
            id=id,
            is_classic=is_classic,
            is_editable=is_editable,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_custom_event(
        self, project_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to delete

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
            await client.events.delete_custom_event(
                project_id=1,
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_custom_event(project_id, event_id, request_options=request_options)
        return _response.data

    async def update_custom_event(
        self,
        project_id: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEvent:
        """
        Update a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEvent
            Return the updated Event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.update_custom_event(
                project_id=1,
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_custom_event(
            project_id,
            event_id,
            archived=archived,
            category=category,
            description=description,
            key=key,
            name=name,
            request_options=request_options,
        )
        return _response.data
