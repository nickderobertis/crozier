

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.subscription import Subscription
from ..types.subscription_list_resource import SubscriptionListResource
from ..types.user_subscription_with_links import UserSubscriptionWithLinks
from .raw_client import AsyncRawAdminClient, RawAdminClient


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

    def get(
        self,
        id: str,
        *,
        deleted: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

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
        client.admin.get(
            id="id",
        )
        """
        _response = self._raw_client.get(id, deleted=deleted, pretty=pretty, request_options=request_options)
        return _response.data

    def put(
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
        Update an existing subscription.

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
        client.admin.put(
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
        _response = self._raw_client.put(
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

    def delete(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Mark a subscription as deleted.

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
        client.admin.delete(
            id="id",
        )
        """
        _response = self._raw_client.delete(id, pretty=pretty, request_options=request_options)
        return _response.data

    def get_all(
        self,
        *,
        before: typing.Optional[int] = None,
        after: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        started: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        created_by: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        created_by_admin: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionListResource:
        """
        Return the list of all registered subscriptions from the latest created to the earliest.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        after : typing.Optional[int]
            Retrieve subscriptions created after given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'not active' if 'false').

        started : typing.Optional[bool]
            Filter subscriptions whether they are started or not (returns all if missing, 'started' if 'true', 'not started' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        created_by : typing.Optional[str]
            Filter subscriptions by creator's identifier

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        created_by_admin : typing.Optional[bool]
            Filter subscriptions whether they have been created by admin or not (returns all if missing, 'created_by_admin' if 'true', 'not created_by_admin' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        page : typing.Optional[int]
            Page ID

        size : typing.Optional[int]
            Page Size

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
        client.admin.get_all()
        """
        _response = self._raw_client.get_all(
            before=before,
            after=after,
            active=active,
            started=started,
            expired=expired,
            created_by=created_by,
            deleted=deleted,
            created_by_admin=created_by_admin,
            pretty=pretty,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    def post(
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
        client.admin.post(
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
        _response = self._raw_client.post(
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

    async def get(
        self,
        id: str,
        *,
        deleted: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserSubscriptionWithLinks:
        """
        Return a single subscription. Only creator can access their subscriptions.

        Parameters
        ----------
        id : str
            ID of subscription to return

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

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
            await client.admin.get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(id, deleted=deleted, pretty=pretty, request_options=request_options)
        return _response.data

    async def put(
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
        Update an existing subscription.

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
            await client.admin.put(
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
        _response = await self._raw_client.put(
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

    async def delete(
        self, id: str, *, pretty: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> UserSubscriptionWithLinks:
        """
        Mark a subscription as deleted.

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
            await client.admin.delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, pretty=pretty, request_options=request_options)
        return _response.data

    async def get_all(
        self,
        *,
        before: typing.Optional[int] = None,
        after: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        started: typing.Optional[bool] = None,
        expired: typing.Optional[bool] = None,
        created_by: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        created_by_admin: typing.Optional[bool] = None,
        pretty: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionListResource:
        """
        Return the list of all registered subscriptions from the latest created to the earliest.

        Parameters
        ----------
        before : typing.Optional[int]
            Retrieve subscriptions created before given timestamp.

        after : typing.Optional[int]
            Retrieve subscriptions created after given timestamp.

        active : typing.Optional[bool]
            Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'not active' if 'false').

        started : typing.Optional[bool]
            Filter subscriptions whether they are started or not (returns all if missing, 'started' if 'true', 'not started' if 'false').

        expired : typing.Optional[bool]
            Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').

        created_by : typing.Optional[str]
            Filter subscriptions by creator's identifier

        deleted : typing.Optional[bool]
            Filter subscriptions whether they are deleted or not.

        created_by_admin : typing.Optional[bool]
            Filter subscriptions whether they have been created by admin or not (returns all if missing, 'created_by_admin' if 'true', 'not created_by_admin' if 'false').

        pretty : typing.Optional[bool]
            Pretty print

        page : typing.Optional[int]
            Page ID

        size : typing.Optional[int]
            Page Size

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
            await client.admin.get_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all(
            before=before,
            after=after,
            active=active,
            started=started,
            expired=expired,
            created_by=created_by,
            deleted=deleted,
            created_by_admin=created_by_admin,
            pretty=pretty,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    async def post(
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
            await client.admin.post(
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
        _response = await self._raw_client.post(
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
