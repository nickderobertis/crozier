

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.operations import Operations
from ..types.operations_flow import OperationsFlow
from ..types.operations_reject import OperationsReject
from ..types.operations_resolve import OperationsResolve
from ..types.operations_user_created import OperationsUserCreated
from .raw_client import AsyncRawOperationsClient, RawOperationsClient
from .types.create_operation_response import CreateOperationResponse
from .types.get_operation_response import GetOperationResponse
from .types.get_operations_response import GetOperationsResponse
from .types.update_operation_response import UpdateOperationResponse
from .types.update_operations_response import UpdateOperationsResponse


OMIT = typing.cast(typing.Any, ...)


class OperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperationsClient
        """
        return self._raw_client

    def get_operations(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetOperationsResponse:
        """
        Get all operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.operations.get_operations()
        """
        _response = self._raw_client.get_operations(request_options=request_options)
        return _response.data

    def create_operation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateOperationResponse:
        """
        Create a new operation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateOperationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.operations.create_operation()
        """
        _response = self._raw_client.create_operation(
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            key=key,
            type=type,
            position_x=position_x,
            position_y=position_y,
            options=options,
            resolve=resolve,
            reject=reject,
            flow=flow,
            date_created=date_created,
            user_created=user_created,
            request_options=request_options,
        )
        return _response.data

    def delete_operations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing operations.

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
        client.operations.delete_operations()
        """
        _response = self._raw_client.delete_operations(request_options=request_options)
        return _response.data

    def update_operations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Operations] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateOperationsResponse:
        """
        Update multiple operations at the same time.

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

        data : typing.Optional[Operations]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOperationsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.operations.update_operations()
        """
        _response = self._raw_client.update_operations(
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

    def get_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOperationResponse:
        """
        Retrieve a single operation by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.operations.get_operation(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_operation(id, request_options=request_options)
        return _response.data

    def delete_operation(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing operation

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
        client.operations.delete_operation(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_operation(id, request_options=request_options)
        return _response.data

    def update_operation(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateOperationResponse:
        """
        Update an existing operation

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOperationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.operations.update_operation(
            id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_operation(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            key=key,
            type=type,
            position_x=position_x,
            position_y=position_y,
            options=options,
            resolve=resolve,
            reject=reject,
            flow=flow,
            date_created=date_created,
            user_created=user_created,
            request_options=request_options,
        )
        return _response.data


class AsyncOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperationsClient
        """
        return self._raw_client

    async def get_operations(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetOperationsResponse:
        """
        Get all operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.operations.get_operations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_operations(request_options=request_options)
        return _response.data

    async def create_operation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateOperationResponse:
        """
        Create a new operation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateOperationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.operations.create_operation()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_operation(
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            key=key,
            type=type,
            position_x=position_x,
            position_y=position_y,
            options=options,
            resolve=resolve,
            reject=reject,
            flow=flow,
            date_created=date_created,
            user_created=user_created,
            request_options=request_options,
        )
        return _response.data

    async def delete_operations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing operations.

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
            await client.operations.delete_operations()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_operations(request_options=request_options)
        return _response.data

    async def update_operations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Operations] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateOperationsResponse:
        """
        Update multiple operations at the same time.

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

        data : typing.Optional[Operations]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOperationsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.operations.update_operations()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_operations(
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

    async def get_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOperationResponse:
        """
        Retrieve a single operation by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.operations.get_operation(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_operation(id, request_options=request_options)
        return _response.data

    async def delete_operation(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing operation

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
            await client.operations.delete_operation(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_operation(id, request_options=request_options)
        return _response.data

    async def update_operation(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateOperationResponse:
        """
        Update an existing operation

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOperationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.operations.update_operation(
                id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_operation(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            name=name,
            key=key,
            type=type,
            position_x=position_x,
            position_y=position_y,
            options=options,
            resolve=resolve,
            reject=reject,
            flow=flow,
            date_created=date_created,
            user_created=user_created,
            request_options=request_options,
        )
        return _response.data
