

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_set_subscription_info import ApiResponseSetSubscriptionInfo
from ..types.api_response_string import ApiResponseString
from ..types.api_response_subscription_info import ApiResponseSubscriptionInfo
from ..types.group import Group
from .raw_client import AsyncRawSubscriptionApiClient, RawSubscriptionApiClient
from .types.get_all_subscriptions_request_direction import GetAllSubscriptionsRequestDirection
from .types.get_all_subscriptions_request_sort_by import GetAllSubscriptionsRequestSortBy


OMIT = typing.cast(typing.Any, ...)


class SubscriptionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubscriptionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubscriptionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubscriptionApiClient
        """
        return self._raw_client

    def set_filter(self, client_uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.set_filter(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.set_filter(client_uid, request_options=request_options)
        return _response.data

    def delete_filter(self, client_uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.delete_filter(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_filter(client_uid, request_options=request_options)
        return _response.data

    def set_active_groups(
        self,
        *,
        request: typing.Sequence[int],
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : typing.Sequence[int]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.set_active_groups(
            request=[1],
        )
        """
        _response = self._raw_client.set_active_groups(
            request=request, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def set_active_groups1(
        self,
        *,
        request: typing.Sequence[Group],
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : typing.Sequence[Group]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi, Group

        client = FernApi()
        client.subscription_api.set_active_groups1(
            request=[Group()],
        )
        """
        _response = self._raw_client.set_active_groups1(
            request=request, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def toggle_incognito(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.toggle_incognito(
            uid="uid",
        )
        """
        _response = self._raw_client.toggle_incognito(uid, request_options=request_options)
        return _response.data

    def add_subscription(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        subaddr: typing.Optional[str] = OMIT,
        subport: typing.Optional[str] = OMIT,
        to: typing.Optional[str] = OMIT,
        xpath: typing.Optional[str] = OMIT,
        filter_groups: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSubscriptionInfo:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        protocol : typing.Optional[str]

        subaddr : typing.Optional[str]

        subport : typing.Optional[str]

        to : typing.Optional[str]

        xpath : typing.Optional[str]

        filter_groups : typing.Optional[str]

        iface : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSubscriptionInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.add_subscription()
        """
        _response = self._raw_client.add_subscription(
            uid=uid,
            protocol=protocol,
            subaddr=subaddr,
            subport=subport,
            to=to,
            xpath=xpath,
            filter_groups=filter_groups,
            iface=iface,
            request_options=request_options,
        )
        return _response.data

    def get_all_subscriptions(
        self,
        *,
        sort_by: typing.Optional[GetAllSubscriptionsRequestSortBy] = None,
        direction: typing.Optional[GetAllSubscriptionsRequestDirection] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetSubscriptionInfo:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllSubscriptionsRequestSortBy]

        direction : typing.Optional[GetAllSubscriptionsRequestDirection]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetSubscriptionInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.get_all_subscriptions()
        """
        _response = self._raw_client.get_all_subscriptions(
            sort_by=sort_by, direction=direction, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    def groups_updated(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.groups_updated(
            username="username",
        )
        """
        _response = self._raw_client.groups_updated(username, request_options=request_options)
        return _response.data

    def delete_subscription(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.subscription_api.delete_subscription(
            uid="uid",
        )
        """
        _response = self._raw_client.delete_subscription(uid, request_options=request_options)
        return _response.data


class AsyncSubscriptionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubscriptionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubscriptionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubscriptionApiClient
        """
        return self._raw_client

    async def set_filter(self, client_uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.set_filter(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_filter(client_uid, request_options=request_options)
        return _response.data

    async def delete_filter(self, client_uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.delete_filter(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_filter(client_uid, request_options=request_options)
        return _response.data

    async def set_active_groups(
        self,
        *,
        request: typing.Sequence[int],
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : typing.Sequence[int]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.set_active_groups(
                request=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_active_groups(
            request=request, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def set_active_groups1(
        self,
        *,
        request: typing.Sequence[Group],
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : typing.Sequence[Group]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Group

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.set_active_groups1(
                request=[Group()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_active_groups1(
            request=request, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def toggle_incognito(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.toggle_incognito(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.toggle_incognito(uid, request_options=request_options)
        return _response.data

    async def add_subscription(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        subaddr: typing.Optional[str] = OMIT,
        subport: typing.Optional[str] = OMIT,
        to: typing.Optional[str] = OMIT,
        xpath: typing.Optional[str] = OMIT,
        filter_groups: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSubscriptionInfo:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        protocol : typing.Optional[str]

        subaddr : typing.Optional[str]

        subport : typing.Optional[str]

        to : typing.Optional[str]

        xpath : typing.Optional[str]

        filter_groups : typing.Optional[str]

        iface : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSubscriptionInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.add_subscription()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_subscription(
            uid=uid,
            protocol=protocol,
            subaddr=subaddr,
            subport=subport,
            to=to,
            xpath=xpath,
            filter_groups=filter_groups,
            iface=iface,
            request_options=request_options,
        )
        return _response.data

    async def get_all_subscriptions(
        self,
        *,
        sort_by: typing.Optional[GetAllSubscriptionsRequestSortBy] = None,
        direction: typing.Optional[GetAllSubscriptionsRequestDirection] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetSubscriptionInfo:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllSubscriptionsRequestSortBy]

        direction : typing.Optional[GetAllSubscriptionsRequestDirection]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetSubscriptionInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.get_all_subscriptions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_subscriptions(
            sort_by=sort_by, direction=direction, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    async def groups_updated(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.groups_updated(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.groups_updated(username, request_options=request_options)
        return _response.data

    async def delete_subscription(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.subscription_api.delete_subscription(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_subscription(uid, request_options=request_options)
        return _response.data
