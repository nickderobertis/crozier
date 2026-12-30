

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.subscription import Subscription
from ..types.subscription_list_resource import SubscriptionListResource
from ..types.user_subscription_with_links import UserSubscriptionWithLinks
from .raw_client import AsyncRawEndUserClient, RawEndUserClient


OMIT = typing.cast(typing.Any, ...)


class EndUserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEndUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEndUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEndUserClient
        """
        return self._raw_client

    def get1(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.end_user.get1(
            id="id",
        )
        """
        _response = self._raw_client.get1(id, pretty=pretty, request_options=request_options)
        return _response.data

    def put1(
        self,
        id_: str,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Update an existing subscription. Only creator can update their own subscriptions.

        Parameters
        ----------
        id_ : str
            ID of subscription to return

        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Successful operation

        Examples
        --------
        from fern import FernApi, Hits, Subscription

        client = FernApi()
        client.end_user.put1(
            id_="id",
            created_by="created_by",
            active=True,
            starts_at=1000000,
            expires_at=1000000,
            title="title",
            subscription=Subscription(
                trigger={"key": {"key": "value"}},
                callback="callback",
                hits=Hits(
                    filter="filter",
                    projection="projection",
                ),
            ),
        )
        """
        _response = self._raw_client.put1(
            id_,
            created_by=created_by,
            active=active,
            starts_at=starts_at,
            expires_at=expires_at,
            title=title,
            subscription=subscription,
            pretty=pretty,
            id=id,
            created_at=created_at,
            modified_at=modified_at,
            created_by_admin=created_by_admin,
            deleted=deleted,
            user_metadatas=user_metadatas,
            request_options=request_options,
        )
        return _response.data

    def delete1(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Mark a subscription as deleted. Only creator can delete their own subscriptions.

        Parameters
        ----------
        id : str
            Subscription ID to delete

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Subscription has been deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.end_user.delete1(
            id="id",
        )
        """
        _response = self._raw_client.delete1(id, pretty=pretty, request_options=request_options)
        return _response.data

    def get_all1(
        self,
        *,
        before: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        size: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionListResource:
        """
        Return the list of all registered subscriptions that are available for current user from the latest created to the earliest.
        Only current user's subscriptions that are not deleted are listed.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'inactive' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        size : typing.Optional[int]
            Page Size

        page : typing.Optional[int]
            Page ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionListResource
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.end_user.get_all1()
        """
        _response = self._raw_client.get_all1(
            before=before,
            active=active,
            expired=expired,
            pretty=pretty,
            size=size,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def post1(
        self,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Register a subscription for further notification.

        Parameters
        ----------
        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Subscription has been registered

        Examples
        --------
        from fern import FernApi, Hits, Subscription

        client = FernApi()
        client.end_user.post1(
            created_by="created_by",
            active=True,
            starts_at=1000000,
            expires_at=1000000,
            title="title",
            subscription=Subscription(
                trigger={"key": {"key": "value"}},
                callback="callback",
                hits=Hits(
                    filter="filter",
                    projection="projection",
                ),
            ),
        )
        """
        _response = self._raw_client.post1(
            created_by=created_by,
            active=active,
            starts_at=starts_at,
            expires_at=expires_at,
            title=title,
            subscription=subscription,
            pretty=pretty,
            id=id,
            created_at=created_at,
            modified_at=modified_at,
            created_by_admin=created_by_admin,
            deleted=deleted,
            user_metadatas=user_metadatas,
            request_options=request_options,
        )
        return _response.data


class AsyncEndUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEndUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEndUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEndUserClient
        """
        return self._raw_client

    async def get1(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.end_user.get1(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get1(id, pretty=pretty, request_options=request_options)
        return _response.data

    async def put1(
        self,
        id_: str,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Update an existing subscription. Only creator can update their own subscriptions.

        Parameters
        ----------
        id_ : str
            ID of subscription to return

        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Hits, Subscription

        client = AsyncFernApi()


        async def main() -> None:
            await client.end_user.put1(
                id_="id",
                created_by="created_by",
                active=True,
                starts_at=1000000,
                expires_at=1000000,
                title="title",
                subscription=Subscription(
                    trigger={"key": {"key": "value"}},
                    callback="callback",
                    hits=Hits(
                        filter="filter",
                        projection="projection",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put1(
            id_,
            created_by=created_by,
            active=active,
            starts_at=starts_at,
            expires_at=expires_at,
            title=title,
            subscription=subscription,
            pretty=pretty,
            id=id,
            created_at=created_at,
            modified_at=modified_at,
            created_by_admin=created_by_admin,
            deleted=deleted,
            user_metadatas=user_metadatas,
            request_options=request_options,
        )
        return _response.data

    async def delete1(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Mark a subscription as deleted. Only creator can delete their own subscriptions.

        Parameters
        ----------
        id : str
            Subscription ID to delete

        pretty : typing.Optional[bool]
            Pretty print

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Subscription has been deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.end_user.delete1(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete1(id, pretty=pretty, request_options=request_options)
        return _response.data

    async def get_all1(
        self,
        *,
        before: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        size: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionListResource:
        """
        Return the list of all registered subscriptions that are available for current user from the latest created to the earliest.
        Only current user's subscriptions that are not deleted are listed.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'inactive' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        size : typing.Optional[int]
            Page Size

        page : typing.Optional[int]
            Page ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionListResource
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.end_user.get_all1()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all1(
            before=before,
            active=active,
            expired=expired,
            pretty=pretty,
            size=size,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def post1(
        self,
        *,
        created_by: str,
        active: bool,
        starts_at: int,
        expires_at: int,
        title: str,
        subscription: Subscription,
        pretty: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        modified_at: typing.Optional[int] = OMIT,
        created_by_admin: typing.Optional[bool] = OMIT,
        deleted: typing.Optional[bool] = OMIT,
        user_metadatas: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Register a subscription for further notification.

        Parameters
        ----------
        created_by : str

        active : bool

        starts_at : int

        expires_at : int

        title : str

        subscription : Subscription

        pretty : typing.Optional[bool]
            Pretty print

        id : typing.Optional[str]

        created_at : typing.Optional[int]

        modified_at : typing.Optional[int]

        created_by_admin : typing.Optional[bool]

        deleted : typing.Optional[bool]

        user_metadatas : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSubscriptionWithLinks
            Subscription has been registered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Hits, Subscription

        client = AsyncFernApi()


        async def main() -> None:
            await client.end_user.post1(
                created_by="created_by",
                active=True,
                starts_at=1000000,
                expires_at=1000000,
                title="title",
                subscription=Subscription(
                    trigger={"key": {"key": "value"}},
                    callback="callback",
                    hits=Hits(
                        filter="filter",
                        projection="projection",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post1(
            created_by=created_by,
            active=active,
            starts_at=starts_at,
            expires_at=expires_at,
            title=title,
            subscription=subscription,
            pretty=pretty,
            id=id,
            created_at=created_at,
            modified_at=modified_at,
            created_by_admin=created_by_admin,
            deleted=deleted,
            user_metadatas=user_metadatas,
            request_options=request_options,
        )
        return _response.data
