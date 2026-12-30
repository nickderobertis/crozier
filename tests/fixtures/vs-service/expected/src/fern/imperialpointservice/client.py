

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.imperialpoint_v1imperial_point import ImperialpointV1ImperialPoint
from ..types.imperialpoint_v1list_points_response import ImperialpointV1ListPointsResponse
from .raw_client import AsyncRawImperialpointserviceClient, RawImperialpointserviceClient
from .types.imperial_point_service_update_point_request_bi_rate_per_hour import (
    ImperialPointServiceUpdatePointRequestBiRatePerHour,
)
from .types.imperialpoint_v1create_point_request_bi_rate_per_hour import ImperialpointV1CreatePointRequestBiRatePerHour


OMIT = typing.cast(typing.Any, ...)


class ImperialpointserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImperialpointserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImperialpointserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImperialpointserviceClient
        """
        return self._raw_client

    def listpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ListPointsResponse:
        """
        List all imperial points.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ListPointsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.listpoints()
        """
        _response = self._raw_client.listpoints(request_options=request_options)
        return _response.data

    def createpoint(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Create a new imperial point. Requires imperialpoint:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing name
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.createpoint(
            name="name",
        )
        """
        _response = self._raw_client.createpoint(
            name=name,
            description=description,
            bi_rate_per_hour=bi_rate_per_hour,
            tree_id=tree_id,
            request_options=request_options,
        )
        return _response.data

    def getpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ImperialPoint:
        """
        Get an imperial point by ID.

         Errors:
           - NOT_FOUND (404): point not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.getpoint(
            id="id",
        )
        """
        _response = self._raw_client.getpoint(id, request_options=request_options)
        return _response.data

    def updatepoint(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Update an imperial point config (name, description, bi_rate, tree_id).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.updatepoint(
            id="id",
        )
        """
        _response = self._raw_client.updatepoint(
            id,
            name=name,
            description=description,
            bi_rate_per_hour=bi_rate_per_hour,
            tree_id=tree_id,
            request_options=request_options,
        )
        return _response.data

    def releasecontrol(
        self, point_id_path_param: str, *, point_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ImperialPoint:
        """
        Release control of an imperial point. Rolls back the last purchased node.
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.releasecontrol(
            point_id_path_param="point_id",
            point_id="point_id",
        )
        """
        _response = self._raw_client.releasecontrol(
            point_id_path_param, point_id=point_id, request_options=request_options
        )
        return _response.data

    def setcontrol(
        self,
        point_id_path_param: str,
        *,
        point_id: str,
        settlement_id: str,
        side: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Set which settlement controls an imperial point.
         If the point was previously controlled by the opposite side, the last
         purchased node in the point's tree is rolled back (no БИ refund).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point or settlement not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - FAILED_PRECONDITION (412): side already controls 2 points
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        settlement_id : str

        side : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.imperialpointservice.setcontrol(
            point_id_path_param="point_id",
            point_id="point_id",
            settlement_id="settlement_id",
            side="side",
        )
        """
        _response = self._raw_client.setcontrol(
            point_id_path_param,
            point_id=point_id,
            settlement_id=settlement_id,
            side=side,
            request_options=request_options,
        )
        return _response.data


class AsyncImperialpointserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImperialpointserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImperialpointserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImperialpointserviceClient
        """
        return self._raw_client

    async def listpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ListPointsResponse:
        """
        List all imperial points.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ListPointsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.listpoints()


        asyncio.run(main())
        """
        _response = await self._raw_client.listpoints(request_options=request_options)
        return _response.data

    async def createpoint(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Create a new imperial point. Requires imperialpoint:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing name
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.createpoint(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createpoint(
            name=name,
            description=description,
            bi_rate_per_hour=bi_rate_per_hour,
            tree_id=tree_id,
            request_options=request_options,
        )
        return _response.data

    async def getpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ImperialPoint:
        """
        Get an imperial point by ID.

         Errors:
           - NOT_FOUND (404): point not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.getpoint(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getpoint(id, request_options=request_options)
        return _response.data

    async def updatepoint(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Update an imperial point config (name, description, bi_rate, tree_id).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.updatepoint(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatepoint(
            id,
            name=name,
            description=description,
            bi_rate_per_hour=bi_rate_per_hour,
            tree_id=tree_id,
            request_options=request_options,
        )
        return _response.data

    async def releasecontrol(
        self, point_id_path_param: str, *, point_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ImperialpointV1ImperialPoint:
        """
        Release control of an imperial point. Rolls back the last purchased node.
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.releasecontrol(
                point_id_path_param="point_id",
                point_id="point_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.releasecontrol(
            point_id_path_param, point_id=point_id, request_options=request_options
        )
        return _response.data

    async def setcontrol(
        self,
        point_id_path_param: str,
        *,
        point_id: str,
        settlement_id: str,
        side: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImperialpointV1ImperialPoint:
        """
        Set which settlement controls an imperial point.
         If the point was previously controlled by the opposite side, the last
         purchased node in the point's tree is rolled back (no БИ refund).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point or settlement not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - FAILED_PRECONDITION (412): side already controls 2 points
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        settlement_id : str

        side : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImperialpointV1ImperialPoint
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.imperialpointservice.setcontrol(
                point_id_path_param="point_id",
                point_id="point_id",
                settlement_id="settlement_id",
                side="side",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.setcontrol(
            point_id_path_param,
            point_id=point_id,
            settlement_id=settlement_id,
            side=side,
            request_options=request_options,
        )
        return _response.data
