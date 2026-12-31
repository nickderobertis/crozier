

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attempt import Attempt
from ..types.attempt_paginated_result import AttemptPaginatedResult
from ..types.destination import Destination
from ..types.destination_create import DestinationCreate
from ..types.destination_update import DestinationUpdate
from ..types.list_tenant_destinations_request_type import ListTenantDestinationsRequestType
from ..types.operator import Operator
from ..types.success_response import SuccessResponse
from .raw_client import AsyncRawDestinationsClient, RawDestinationsClient
from .types.list_tenant_destination_attempts_request_dir import ListTenantDestinationAttemptsRequestDir
from .types.list_tenant_destination_attempts_request_order_by import ListTenantDestinationAttemptsRequestOrderBy
from .types.list_tenant_destination_attempts_request_status import ListTenantDestinationAttemptsRequestStatus


OMIT = typing.cast(typing.Any, ...)


class DestinationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDestinationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDestinationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDestinationsClient
        """
        return self._raw_client

    def list_tenant_destinations(
        self,
        tenant_id: str,
        *,
        type: typing.Optional[ListTenantDestinationsRequestType] = None,
        topics: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Destination]:
        """
        Return a list of the destinations for the tenant. The endpoint is not paged.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        type : typing.Optional[ListTenantDestinationsRequestType]
            Filter destinations by type(s). Use bracket notation for multiple values (e.g., `type[0]=webhook&type[1]=aws_sqs`).

        topics : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter destinations by supported topic(s). Use bracket notation for multiple values (e.g., `topics[0]=user.created&topics[1]=user.deleted`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Destination]
            A list of destinations.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.list_tenant_destinations(
            tenant_id="tenant_id",
        )
        """
        _response = self._raw_client.list_tenant_destinations(
            tenant_id, type=type, topics=topics, request_options=request_options
        )
        return _response.data

    def create_tenant_destination(
        self, tenant_id: str, *, request: DestinationCreate, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Creates a new destination for the tenant. The request body structure depends on the `type`.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request : DestinationCreate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination created successfully.

        Examples
        --------
        from fern import DestinationCreate_Webhook, FernApi, TopicsZero, WebhookConfig

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.create_tenant_destination(
            tenant_id="tenant_id",
            request=DestinationCreate_Webhook(
                topics=TopicsZero.ALL,
                config=WebhookConfig(
                    url="https://example.com/webhooks/user",
                ),
            ),
        )
        """
        _response = self._raw_client.create_tenant_destination(
            tenant_id, request=request, request_options=request_options
        )
        return _response.data

    def get_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Retrieves details for a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.get_tenant_destination(
            tenant_id="tenant_id",
            destination_id="destination_id",
        )
        """
        _response = self._raw_client.get_tenant_destination(tenant_id, destination_id, request_options=request_options)
        return _response.data

    def delete_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Deletes a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success confirmation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.delete_tenant_destination(
            tenant_id="tenant_id",
            destination_id="destination_id",
        )
        """
        _response = self._raw_client.delete_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    def update_tenant_destination(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        request: DestinationUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Destination:
        """
        Updates the configuration of an existing destination. The request body structure depends on the destination's `type`. Type itself cannot be updated. May return an OAuth redirect URL for certain types.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request : DestinationUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination updated successfully or OAuth redirect needed.

        Examples
        --------
        from fern import DestinationUpdate_Webhook, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.update_tenant_destination(
            tenant_id="tenant_id",
            destination_id="destination_id",
            request=DestinationUpdate_Webhook(),
        )
        """
        _response = self._raw_client.update_tenant_destination(
            tenant_id, destination_id, request=request, request_options=request_options
        )
        return _response.data

    def enable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Enables a previously disabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination enabled successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.enable_tenant_destination(
            tenant_id="tenant_id",
            destination_id="destination_id",
        )
        """
        _response = self._raw_client.enable_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    def disable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Disables a previously enabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination disabled successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.disable_tenant_destination(
            tenant_id="tenant_id",
            destination_id="destination_id",
        )
        """
        _response = self._raw_client.disable_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    def list_tenant_destination_attempts(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        status: typing.Optional[ListTenantDestinationAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListTenantDestinationAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListTenantDestinationAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AttemptPaginatedResult:
        """
        Retrieves a paginated list of attempts scoped to a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        status : typing.Optional[ListTenantDestinationAttemptsRequestStatus]
            Filter attempts by status.

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter attempts by event time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        order_by : typing.Optional[ListTenantDestinationAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListTenantDestinationAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttemptPaginatedResult
            A paginated list of attempts for the destination.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.list_tenant_destination_attempts(
            tenant_id="tenant_id",
            destination_id="destination_id",
        )
        """
        _response = self._raw_client.list_tenant_destination_attempts(
            tenant_id,
            destination_id,
            event_id=event_id,
            status=status,
            topic=topic,
            time=time,
            limit=limit,
            next=next,
            prev=prev,
            include=include,
            order_by=order_by,
            dir=dir,
            request_options=request_options,
        )
        return _response.data

    def get_tenant_destination_attempt(
        self,
        tenant_id: str,
        destination_id: str,
        attempt_id: str,
        *,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attempt:
        """
        Retrieves details for a specific attempt scoped to a destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        attempt_id : str
            The ID of the attempt.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attempt
            Attempt details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.destinations.get_tenant_destination_attempt(
            tenant_id="tenant_id",
            destination_id="destination_id",
            attempt_id="attempt_id",
        )
        """
        _response = self._raw_client.get_tenant_destination_attempt(
            tenant_id, destination_id, attempt_id, include=include, request_options=request_options
        )
        return _response.data


class AsyncDestinationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDestinationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDestinationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDestinationsClient
        """
        return self._raw_client

    async def list_tenant_destinations(
        self,
        tenant_id: str,
        *,
        type: typing.Optional[ListTenantDestinationsRequestType] = None,
        topics: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Destination]:
        """
        Return a list of the destinations for the tenant. The endpoint is not paged.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        type : typing.Optional[ListTenantDestinationsRequestType]
            Filter destinations by type(s). Use bracket notation for multiple values (e.g., `type[0]=webhook&type[1]=aws_sqs`).

        topics : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter destinations by supported topic(s). Use bracket notation for multiple values (e.g., `topics[0]=user.created&topics[1]=user.deleted`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Destination]
            A list of destinations.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.list_tenant_destinations(
                tenant_id="tenant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tenant_destinations(
            tenant_id, type=type, topics=topics, request_options=request_options
        )
        return _response.data

    async def create_tenant_destination(
        self, tenant_id: str, *, request: DestinationCreate, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Creates a new destination for the tenant. The request body structure depends on the `type`.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request : DestinationCreate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination created successfully.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            DestinationCreate_Webhook,
            TopicsZero,
            WebhookConfig,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.create_tenant_destination(
                tenant_id="tenant_id",
                request=DestinationCreate_Webhook(
                    topics=TopicsZero.ALL,
                    config=WebhookConfig(
                        url="https://example.com/webhooks/user",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tenant_destination(
            tenant_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Retrieves details for a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.get_tenant_destination(
                tenant_id="tenant_id",
                destination_id="destination_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    async def delete_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Deletes a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success confirmation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.delete_tenant_destination(
                tenant_id="tenant_id",
                destination_id="destination_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    async def update_tenant_destination(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        request: DestinationUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Destination:
        """
        Updates the configuration of an existing destination. The request body structure depends on the destination's `type`. Type itself cannot be updated. May return an OAuth redirect URL for certain types.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request : DestinationUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination updated successfully or OAuth redirect needed.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DestinationUpdate_Webhook

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.update_tenant_destination(
                tenant_id="tenant_id",
                destination_id="destination_id",
                request=DestinationUpdate_Webhook(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tenant_destination(
            tenant_id, destination_id, request=request, request_options=request_options
        )
        return _response.data

    async def enable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Enables a previously disabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination enabled successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.enable_tenant_destination(
                tenant_id="tenant_id",
                destination_id="destination_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    async def disable_tenant_destination(
        self, tenant_id: str, destination_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Destination:
        """
        Disables a previously enabled destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Destination
            Destination disabled successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.disable_tenant_destination(
                tenant_id="tenant_id",
                destination_id="destination_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_tenant_destination(
            tenant_id, destination_id, request_options=request_options
        )
        return _response.data

    async def list_tenant_destination_attempts(
        self,
        tenant_id: str,
        destination_id: str,
        *,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        status: typing.Optional[ListTenantDestinationAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListTenantDestinationAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListTenantDestinationAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AttemptPaginatedResult:
        """
        Retrieves a paginated list of attempts scoped to a specific destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        status : typing.Optional[ListTenantDestinationAttemptsRequestStatus]
            Filter attempts by status.

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter attempts by event time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        order_by : typing.Optional[ListTenantDestinationAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListTenantDestinationAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttemptPaginatedResult
            A paginated list of attempts for the destination.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.list_tenant_destination_attempts(
                tenant_id="tenant_id",
                destination_id="destination_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tenant_destination_attempts(
            tenant_id,
            destination_id,
            event_id=event_id,
            status=status,
            topic=topic,
            time=time,
            limit=limit,
            next=next,
            prev=prev,
            include=include,
            order_by=order_by,
            dir=dir,
            request_options=request_options,
        )
        return _response.data

    async def get_tenant_destination_attempt(
        self,
        tenant_id: str,
        destination_id: str,
        attempt_id: str,
        *,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attempt:
        """
        Retrieves details for a specific attempt scoped to a destination.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        destination_id : str
            The ID of the destination.

        attempt_id : str
            The ID of the attempt.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary
            - `event.data`: Include full event with payload data
            - `response_data`: Include response body and headers
            - `destination`: Include the full destination object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attempt
            Attempt details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.destinations.get_tenant_destination_attempt(
                tenant_id="tenant_id",
                destination_id="destination_id",
                attempt_id="attempt_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant_destination_attempt(
            tenant_id, destination_id, attempt_id, include=include, request_options=request_options
        )
        return _response.data
