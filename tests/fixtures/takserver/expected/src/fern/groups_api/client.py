

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_collection_group import ApiResponseCollectionGroup
from ..types.api_response_group import ApiResponseGroup
from ..types.api_response_sorted_set_user import ApiResponseSortedSetUser
from ..types.api_response_user_groups import ApiResponseUserGroups
from .raw_client import AsyncRawGroupsApiClient, RawGroupsApiClient
from .types.get_group_request_direction import GetGroupRequestDirection


class GroupsApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGroupsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGroupsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGroupsApiClient
        """
        return self._raw_client

    def get_user(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseUserGroups:
        """
        Parameters
        ----------
        connection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseUserGroups
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups_api.get_user(
            connection_id="connectionId",
        )
        """
        _response = self._raw_client.get_user(connection_id, request_options=request_options)
        return _response.data

    def get_all_users2(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseSortedSetUser:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetUser
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups_api.get_all_users2()
        """
        _response = self._raw_client.get_all_users2(request_options=request_options)
        return _response.data

    def get_group(
        self, name: str, direction: GetGroupRequestDirection, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseGroup:
        """
        Parameters
        ----------
        name : str

        direction : GetGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseGroup
            OK

        Examples
        --------
        from fern.groups_api import GetGroupRequestDirection

        from fern import FernApi

        client = FernApi()
        client.groups_api.get_group(
            name="name",
            direction=GetGroupRequestDirection.IN,
        )
        """
        _response = self._raw_client.get_group(name, direction, request_options=request_options)
        return _response.data

    def get_group_cache_enabled(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups_api.get_group_cache_enabled()
        """
        _response = self._raw_client.get_group_cache_enabled(request_options=request_options)
        return _response.data

    def get_all_groups(
        self,
        *,
        use_cache: typing.Optional[bool] = None,
        send_latest_sa: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseCollectionGroup:
        """
        Parameters
        ----------
        use_cache : typing.Optional[bool]

        send_latest_sa : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionGroup
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups_api.get_all_groups()
        """
        _response = self._raw_client.get_all_groups(
            use_cache=use_cache, send_latest_sa=send_latest_sa, request_options=request_options
        )
        return _response.data


class AsyncGroupsApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGroupsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGroupsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGroupsApiClient
        """
        return self._raw_client

    async def get_user(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseUserGroups:
        """
        Parameters
        ----------
        connection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseUserGroups
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups_api.get_user(
                connection_id="connectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(connection_id, request_options=request_options)
        return _response.data

    async def get_all_users2(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetUser:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetUser
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups_api.get_all_users2()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_users2(request_options=request_options)
        return _response.data

    async def get_group(
        self, name: str, direction: GetGroupRequestDirection, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseGroup:
        """
        Parameters
        ----------
        name : str

        direction : GetGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseGroup
            OK

        Examples
        --------
        import asyncio

        from fern.groups_api import GetGroupRequestDirection

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups_api.get_group(
                name="name",
                direction=GetGroupRequestDirection.IN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_group(name, direction, request_options=request_options)
        return _response.data

    async def get_group_cache_enabled(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups_api.get_group_cache_enabled()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_group_cache_enabled(request_options=request_options)
        return _response.data

    async def get_all_groups(
        self,
        *,
        use_cache: typing.Optional[bool] = None,
        send_latest_sa: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseCollectionGroup:
        """
        Parameters
        ----------
        use_cache : typing.Optional[bool]

        send_latest_sa : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionGroup
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups_api.get_all_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_groups(
            use_cache=use_cache, send_latest_sa=send_latest_sa, request_options=request_options
        )
        return _response.data
