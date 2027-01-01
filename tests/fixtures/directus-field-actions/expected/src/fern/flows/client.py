

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.flows import Flows
from ..types.flows_operation import FlowsOperation
from ..types.flows_operations_item import FlowsOperationsItem
from ..types.flows_status import FlowsStatus
from ..types.flows_user_created import FlowsUserCreated
from .raw_client import AsyncRawFlowsClient, RawFlowsClient
from .types.create_flow_response import CreateFlowResponse
from .types.get_flow_response import GetFlowResponse
from .types.get_flows_response import GetFlowsResponse
from .types.update_flow_response import UpdateFlowResponse
from .types.update_flows_response import UpdateFlowsResponse


OMIT = typing.cast(typing.Any, ...)


class FlowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFlowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFlowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFlowsClient
        """
        return self._raw_client

    def get_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetFlowsResponse:
        """
        Get all flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFlowsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.get_flows()
        """
        _response = self._raw_client.get_flows(request_options=request_options)
        return _response.data

    def create_flow(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFlowResponse:
        """
        Create a new flow.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFlowResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.create_flow()
        """
        _response = self._raw_client.create_flow(
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            icon=icon,
            color=color,
            description=description,
            status=status,
            trigger=trigger,
            accountability=accountability,
            options=options,
            operation=operation,
            date_created=date_created,
            user_created=user_created,
            operations=operations,
            request_options=request_options,
        )
        return _response.data

    def delete_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.delete_flows()
        """
        _response = self._raw_client.delete_flows(request_options=request_options)
        return _response.data

    def update_flows(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Flows] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFlowsResponse:
        """
        Update multiple flows at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[Flows]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFlowsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.update_flows()
        """
        _response = self._raw_client.update_flows(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    def get_flow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetFlowResponse:
        """
        Retrieve a single flow by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFlowResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.get_flow(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_flow(id, request_options=request_options)
        return _response.data

    def delete_flow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing flow

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.delete_flow(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_flow(id, request_options=request_options)
        return _response.data

    def update_flow(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFlowResponse:
        """
        Update an existing flow

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFlowResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.flows.update_flow(
            id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_flow(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            icon=icon,
            color=color,
            description=description,
            status=status,
            trigger=trigger,
            accountability=accountability,
            options=options,
            operation=operation,
            date_created=date_created,
            user_created=user_created,
            operations=operations,
            request_options=request_options,
        )
        return _response.data


class AsyncFlowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFlowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFlowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFlowsClient
        """
        return self._raw_client

    async def get_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetFlowsResponse:
        """
        Get all flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFlowsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.get_flows()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_flows(request_options=request_options)
        return _response.data

    async def create_flow(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFlowResponse:
        """
        Create a new flow.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFlowResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.create_flow()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_flow(
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            icon=icon,
            color=color,
            description=description,
            status=status,
            trigger=trigger,
            accountability=accountability,
            options=options,
            operation=operation,
            date_created=date_created,
            user_created=user_created,
            operations=operations,
            request_options=request_options,
        )
        return _response.data

    async def delete_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing flows.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.delete_flows()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_flows(request_options=request_options)
        return _response.data

    async def update_flows(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Flows] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFlowsResponse:
        """
        Update multiple flows at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[Flows]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFlowsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.update_flows()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_flows(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    async def get_flow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetFlowResponse:
        """
        Retrieve a single flow by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFlowResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.get_flow(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_flow(id, request_options=request_options)
        return _response.data

    async def delete_flow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing flow

        Parameters
        ----------
        id : str
            Unique identifier for the object.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.delete_flow(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_flow(id, request_options=request_options)
        return _response.data

    async def update_flow(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFlowResponse:
        """
        Update an existing flow

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFlowResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.flows.update_flow(
                id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_flow(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            icon=icon,
            color=color,
            description=description,
            status=status,
            trigger=trigger,
            accountability=accountability,
            options=options,
            operation=operation,
            date_created=date_created,
            user_created=user_created,
            operations=operations,
            request_options=request_options,
        )
        return _response.data
