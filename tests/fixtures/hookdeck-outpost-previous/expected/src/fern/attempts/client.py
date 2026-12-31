

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attempt import Attempt
from ..types.attempt_paginated_result import AttemptPaginatedResult
from ..types.list_attempts_request_destination_type import ListAttemptsRequestDestinationType
from ..types.operator import Operator
from .raw_client import AsyncRawAttemptsClient, RawAttemptsClient
from .types.list_attempts_request_dir import ListAttemptsRequestDir
from .types.list_attempts_request_order_by import ListAttemptsRequestOrderBy
from .types.list_attempts_request_status import ListAttemptsRequestStatus


class AttemptsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttemptsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttemptsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttemptsClient
        """
        return self._raw_client

    def list_attempts(
        self,
        *,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_type: typing.Optional[ListAttemptsRequestDestinationType] = None,
        status: typing.Optional[ListAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AttemptPaginatedResult:
        """
        Retrieves a paginated list of attempts.

        When authenticated with a Tenant JWT, returns only attempts belonging to that tenant.
        When authenticated with Admin API Key, returns attempts across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns attempts from all tenants.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by destination ID(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        destination_type : typing.Optional[ListAttemptsRequestDestinationType]
            Filter attempts by destination type(s). Use bracket notation for multiple values (e.g., `destination_type[0]=webhook&destination_type[1]=aws_sqs`).

        status : typing.Optional[ListAttemptsRequestStatus]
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

        order_by : typing.Optional[ListAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttemptPaginatedResult
            A paginated list of attempts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attempts.list_attempts()
        """
        _response = self._raw_client.list_attempts(
            tenant_id=tenant_id,
            event_id=event_id,
            destination_id=destination_id,
            destination_type=destination_type,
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

    def get_attempt(
        self,
        attempt_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attempt:
        """
        Retrieves details for a specific attempt.

        When authenticated with a Tenant JWT, only attempts belonging to that tenant can be accessed.
        When authenticated with Admin API Key, attempts from any tenant can be accessed.

        Parameters
        ----------
        attempt_id : str
            The ID of the attempt.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the attempt does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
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
        client.attempts.get_attempt(
            attempt_id="attempt_id",
        )
        """
        _response = self._raw_client.get_attempt(
            attempt_id, tenant_id=tenant_id, include=include, request_options=request_options
        )
        return _response.data


class AsyncAttemptsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttemptsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttemptsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttemptsClient
        """
        return self._raw_client

    async def list_attempts(
        self,
        *,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_type: typing.Optional[ListAttemptsRequestDestinationType] = None,
        status: typing.Optional[ListAttemptsRequestStatus] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order_by: typing.Optional[ListAttemptsRequestOrderBy] = None,
        dir: typing.Optional[ListAttemptsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AttemptPaginatedResult:
        """
        Retrieves a paginated list of attempts.

        When authenticated with a Tenant JWT, returns only attempts belonging to that tenant.
        When authenticated with Admin API Key, returns attempts across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns attempts from all tenants.

        event_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter attempts by destination ID(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        destination_type : typing.Optional[ListAttemptsRequestDestinationType]
            Filter attempts by destination type(s). Use bracket notation for multiple values (e.g., `destination_type[0]=webhook&destination_type[1]=aws_sqs`).

        status : typing.Optional[ListAttemptsRequestStatus]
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

        order_by : typing.Optional[ListAttemptsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListAttemptsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AttemptPaginatedResult
            A paginated list of attempts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attempts.list_attempts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_attempts(
            tenant_id=tenant_id,
            event_id=event_id,
            destination_id=destination_id,
            destination_type=destination_type,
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

    async def get_attempt(
        self,
        attempt_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attempt:
        """
        Retrieves details for a specific attempt.

        When authenticated with a Tenant JWT, only attempts belonging to that tenant can be accessed.
        When authenticated with Admin API Key, attempts from any tenant can be accessed.

        Parameters
        ----------
        attempt_id : str
            The ID of the attempt.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the attempt does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
            - `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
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
            await client.attempts.get_attempt(
                attempt_id="attempt_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attempt(
            attempt_id, tenant_id=tenant_id, include=include, request_options=request_options
        )
        return _response.data
