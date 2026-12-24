

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user import User
from .raw_client import AsyncRawAdminClient, RawAdminClient
from .types.get_admin_dashboard_response import GetAdminDashboardResponse
from .types.get_admin_system_health_response import GetAdminSystemHealthResponse
from .types.get_admin_users_response import GetAdminUsersResponse
from .types.get_health_response import GetHealthResponse
from .types.post_admin_users_request_tier import PostAdminUsersRequestTier
from .types.put_admin_users_username_request_tier import PutAdminUsersUsernameRequestTier


OMIT = typing.cast(typing.Any, ...)


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def admin_dashboard_with_analytics_overview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminDashboardResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminDashboardResponse
            Complete dashboard data with analytics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.admin_dashboard_with_analytics_overview()
        """
        _response = self._raw_client.admin_dashboard_with_analytics_overview(request_options=request_options)
        return _response.data

    def list_all_users_admin_only(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminUsersResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminUsersResponse
            List of users

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.list_all_users_admin_only()
        """
        _response = self._raw_client.list_all_users_admin_only(request_options=request_options)
        return _response.data

    def create_user_admin_only(
        self,
        *,
        username: str,
        password: str,
        email: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        tier: typing.Optional[PostAdminUsersRequestTier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : str

        password : str

        email : typing.Optional[str]

        is_admin : typing.Optional[bool]

        tier : typing.Optional[PostAdminUsersRequestTier]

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
        client.admin.create_user_admin_only(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.create_user_admin_only(
            username=username,
            password=password,
            email=email,
            is_admin=is_admin,
            tier=tier,
            request_options=request_options,
        )
        return _response.data

    def update_user_admin_only(
        self,
        username: str,
        *,
        password: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        tier: typing.Optional[PutAdminUsersUsernameRequestTier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : str

        password : typing.Optional[str]

        is_admin : typing.Optional[bool]

        tier : typing.Optional[PutAdminUsersUsernameRequestTier]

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
        client.admin.update_user_admin_only(
            username="username",
        )
        """
        _response = self._raw_client.update_user_admin_only(
            username, password=password, is_admin=is_admin, tier=tier, request_options=request_options
        )
        return _response.data

    def delete_user_admin_only(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        username : str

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
        client.admin.delete_user_admin_only(
            username="username",
        )
        """
        _response = self._raw_client.delete_user_admin_only(username, request_options=request_options)
        return _response.data

    def get_active_users_admin_only(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of active users

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.get_active_users_admin_only()
        """
        _response = self._raw_client.get_active_users_admin_only(days=days, request_options=request_options)
        return _response.data

    def system_health_check_admin_only(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminSystemHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminSystemHealthResponse
            System health status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.system_health_check_admin_only()
        """
        _response = self._raw_client.system_health_check_admin_only(request_options=request_options)
        return _response.data

    def api_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthResponse
            API is healthy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.api_health_check()
        """
        _response = self._raw_client.api_health_check(request_options=request_options)
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def admin_dashboard_with_analytics_overview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminDashboardResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminDashboardResponse
            Complete dashboard data with analytics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.admin_dashboard_with_analytics_overview()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_dashboard_with_analytics_overview(request_options=request_options)
        return _response.data

    async def list_all_users_admin_only(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminUsersResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminUsersResponse
            List of users

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.list_all_users_admin_only()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_users_admin_only(request_options=request_options)
        return _response.data

    async def create_user_admin_only(
        self,
        *,
        username: str,
        password: str,
        email: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        tier: typing.Optional[PostAdminUsersRequestTier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : str

        password : str

        email : typing.Optional[str]

        is_admin : typing.Optional[bool]

        tier : typing.Optional[PostAdminUsersRequestTier]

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
            await client.admin.create_user_admin_only(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user_admin_only(
            username=username,
            password=password,
            email=email,
            is_admin=is_admin,
            tier=tier,
            request_options=request_options,
        )
        return _response.data

    async def update_user_admin_only(
        self,
        username: str,
        *,
        password: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        tier: typing.Optional[PutAdminUsersUsernameRequestTier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : str

        password : typing.Optional[str]

        is_admin : typing.Optional[bool]

        tier : typing.Optional[PutAdminUsersUsernameRequestTier]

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
            await client.admin.update_user_admin_only(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_admin_only(
            username, password=password, is_admin=is_admin, tier=tier, request_options=request_options
        )
        return _response.data

    async def delete_user_admin_only(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        username : str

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
            await client.admin.delete_user_admin_only(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_admin_only(username, request_options=request_options)
        return _response.data

    async def get_active_users_admin_only(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of active users

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.get_active_users_admin_only()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_users_admin_only(days=days, request_options=request_options)
        return _response.data

    async def system_health_check_admin_only(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAdminSystemHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAdminSystemHealthResponse
            System health status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.system_health_check_admin_only()


        asyncio.run(main())
        """
        _response = await self._raw_client.system_health_check_admin_only(request_options=request_options)
        return _response.data

    async def api_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthResponse
            API is healthy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.api_health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.api_health_check(request_options=request_options)
        return _response.data
