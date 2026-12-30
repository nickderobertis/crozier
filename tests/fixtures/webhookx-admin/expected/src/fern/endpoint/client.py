

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.endpoint import Endpoint
from ..types.endpoint_request import EndpointRequest
from ..types.endpoint_retry import EndpointRetry
from ..types.get_workspaces_ws_id_endpoints_request_created_at import GetWorkspacesWsIdEndpointsRequestCreatedAt
from ..types.metadata import Metadata
from ..types.rate_limit import RateLimit
from .raw_client import AsyncRawEndpointClient, RawEndpointClient
from .types.get_workspaces_ws_id_endpoints_request_sort import GetWorkspacesWsIdEndpointsRequestSort
from .types.get_workspaces_ws_id_endpoints_response_one import GetWorkspacesWsIdEndpointsResponseOne


OMIT = typing.cast(typing.Any, ...)


class EndpointClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEndpointClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEndpointClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEndpointClient
        """
        return self._raw_client

    def list_endpoints(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEndpointsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdEndpointsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEndpointsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdEndpointsResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.endpoint.list_endpoints(
            ws_id="default",
        )
        """
        _response = self._raw_client.list_endpoints(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            enabled=enabled,
            created_at=created_at,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def create_a_endpoint(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.endpoint.create_a_endpoint(
            ws_id="default",
        )
        """
        _response = self._raw_client.create_a_endpoint(
            ws_id,
            id=id,
            name=name,
            description=description,
            enabled=enabled,
            request=request,
            retry=retry,
            events=events,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.endpoint.retrieve_a_endpoint(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.retrieve_a_endpoint(ws_id, id, request_options=request_options)
        return _response.data

    def update_a_endpoint(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.endpoint.update_a_endpoint(
            ws_id="default",
            id_="id",
        )
        """
        _response = self._raw_client.update_a_endpoint(
            ws_id,
            id_,
            id=id,
            name=name,
            description=description,
            enabled=enabled,
            request=request,
            retry=retry,
            events=events,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.endpoint.delete_a_endpoint(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.delete_a_endpoint(ws_id, id, request_options=request_options)
        return _response.data


class AsyncEndpointClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEndpointClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEndpointClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEndpointClient
        """
        return self._raw_client

    async def list_endpoints(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEndpointsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdEndpointsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEndpointsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdEndpointsResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.endpoint.list_endpoints(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_endpoints(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            name=name,
            enabled=enabled,
            created_at=created_at,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def create_a_endpoint(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.endpoint.create_a_endpoint(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_endpoint(
            ws_id,
            id=id,
            name=name,
            description=description,
            enabled=enabled,
            request=request,
            retry=retry,
            events=events,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.endpoint.retrieve_a_endpoint(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_endpoint(ws_id, id, request_options=request_options)
        return _response.data

    async def update_a_endpoint(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.endpoint.update_a_endpoint(
                ws_id="default",
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_endpoint(
            ws_id,
            id_,
            id=id,
            name=name,
            description=description,
            enabled=enabled,
            request=request,
            retry=retry,
            events=events,
            metadata=metadata,
            rate_limit=rate_limit,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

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
            await client.endpoint.delete_a_endpoint(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_endpoint(ws_id, id, request_options=request_options)
        return _response.data
