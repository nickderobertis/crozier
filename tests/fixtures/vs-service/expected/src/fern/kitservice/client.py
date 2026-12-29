

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.kit_v1assign_kit_to_user_response import KitV1AssignKitToUserResponse
from ..types.kit_v1get_available_kits_response import KitV1GetAvailableKitsResponse
from ..types.kit_v1list_user_assignments_response import KitV1ListUserAssignmentsResponse
from .raw_client import AsyncRawKitserviceClient, RawKitserviceClient


OMIT = typing.cast(typing.Any, ...)


class KitserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKitserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKitserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKitserviceClient
        """
        return self._raw_client

    def getavailablekits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KitV1GetAvailableKitsResponse:
        """
        Get all available kits that can be assigned to users.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1GetAvailableKitsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.kitservice.getavailablekits()
        """
        _response = self._raw_client.getavailablekits(request_options=request_options)
        return _response.data

    def assignkittouser(
        self,
        kit_name_path_param: str,
        *,
        user_id: typing.Optional[str] = OMIT,
        user_game_name: typing.Optional[str] = OMIT,
        kit_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KitV1AssignKitToUserResponse:
        """
        Assign a specific kit to a user. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields or invalid timestamps
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_name_path_param : str

        user_id : typing.Optional[str]

        user_game_name : typing.Optional[str]

        kit_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1AssignKitToUserResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.kitservice.assignkittouser(
            kit_name_path_param="kit_name",
        )
        """
        _response = self._raw_client.assignkittouser(
            kit_name_path_param,
            user_id=user_id,
            user_game_name=user_game_name,
            kit_name=kit_name,
            request_options=request_options,
        )
        return _response.data

    def listuserassignments(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KitV1ListUserAssignmentsResponse:
        """
        List all kit assignments for a specific user. Caller must match user_id.

         Errors:
           - PERMISSION_DENIED (403): cannot list assignments for another user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1ListUserAssignmentsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.kitservice.listuserassignments(
            user_id="user_id",
        )
        """
        _response = self._raw_client.listuserassignments(user_id, request_options=request_options)
        return _response.data


class AsyncKitserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKitserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKitserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKitserviceClient
        """
        return self._raw_client

    async def getavailablekits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KitV1GetAvailableKitsResponse:
        """
        Get all available kits that can be assigned to users.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1GetAvailableKitsResponse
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
            await client.kitservice.getavailablekits()


        asyncio.run(main())
        """
        _response = await self._raw_client.getavailablekits(request_options=request_options)
        return _response.data

    async def assignkittouser(
        self,
        kit_name_path_param: str,
        *,
        user_id: typing.Optional[str] = OMIT,
        user_game_name: typing.Optional[str] = OMIT,
        kit_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KitV1AssignKitToUserResponse:
        """
        Assign a specific kit to a user. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields or invalid timestamps
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_name_path_param : str

        user_id : typing.Optional[str]

        user_game_name : typing.Optional[str]

        kit_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1AssignKitToUserResponse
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
            await client.kitservice.assignkittouser(
                kit_name_path_param="kit_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assignkittouser(
            kit_name_path_param,
            user_id=user_id,
            user_game_name=user_game_name,
            kit_name=kit_name,
            request_options=request_options,
        )
        return _response.data

    async def listuserassignments(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KitV1ListUserAssignmentsResponse:
        """
        List all kit assignments for a specific user. Caller must match user_id.

         Errors:
           - PERMISSION_DENIED (403): cannot list assignments for another user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KitV1ListUserAssignmentsResponse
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
            await client.kitservice.listuserassignments(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listuserassignments(user_id, request_options=request_options)
        return _response.data
