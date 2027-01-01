

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.subscription import Subscription
from ..types.subscription_config import SubscriptionConfig
from ..types.subscription_filters import SubscriptionFilters
from ..types.subscription_status import SubscriptionStatus
from .raw_client import AsyncRawManageSubscriptionsClient, RawManageSubscriptionsClient


OMIT = typing.cast(typing.Any, ...)


class ManageSubscriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageSubscriptionsClient
        """
        return self._raw_client

    def get_subscriptions(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Gets a list of all subscription for a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            The list of subscriptions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_subscriptions.get_subscriptions(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.get_subscriptions(space_id, request_options=request_options)
        return _response.data

    def post_subscription(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        destination: typing.Optional[str] = OMIT,
        config: typing.Optional[SubscriptionConfig] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        filter: typing.Optional[SubscriptionFilters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        Creates a subscription.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The uniques identifier for the subscription.

        source : typing.Optional[str]
            The source for the subscribed notification (usually the space).

        destination : typing.Optional[str]
            The destination for the subscribed notification.

        config : typing.Optional[SubscriptionConfig]

        status : typing.Optional[SubscriptionStatus]
            The status of the subscription.

        filter : typing.Optional[SubscriptionFilters]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        from fern import FernApi, SubscriptionConfig, SubscriptionConfigType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_subscriptions.post_subscription(
            space_id="spaceId",
            id="my-subscription-id",
            destination="string",
            config=SubscriptionConfig(
                type=SubscriptionConfigType.PER_FEATURE,
            ),
        )
        """
        _response = self._raw_client.post_subscription(
            space_id,
            id=id,
            source=source,
            destination=destination,
            config=config,
            status=status,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def get_subscription(
        self, space_id: str, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Returns the subscription definition

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_subscriptions.get_subscription(
            space_id="spaceId",
            subscription_id="subscriptionId",
        )
        """
        _response = self._raw_client.get_subscription(space_id, subscription_id, request_options=request_options)
        return _response.data

    def put_subscription(
        self,
        space_id: str,
        subscription_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        destination: typing.Optional[str] = OMIT,
        config: typing.Optional[SubscriptionConfig] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        filter: typing.Optional[SubscriptionFilters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        Creates or replaces a subscription to a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        id : typing.Optional[str]
            The uniques identifier for the subscription.

        source : typing.Optional[str]
            The source for the subscribed notification (usually the space).

        destination : typing.Optional[str]
            The destination for the subscribed notification.

        config : typing.Optional[SubscriptionConfig]

        status : typing.Optional[SubscriptionStatus]
            The status of the subscription.

        filter : typing.Optional[SubscriptionFilters]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        from fern import FernApi, SubscriptionConfig, SubscriptionConfigType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_subscriptions.put_subscription(
            space_id="spaceId",
            subscription_id="subscriptionId",
            id="my-subscription-id",
            destination="string",
            config=SubscriptionConfig(
                type=SubscriptionConfigType.PER_FEATURE,
            ),
        )
        """
        _response = self._raw_client.put_subscription(
            space_id,
            subscription_id,
            id=id,
            source=source,
            destination=destination,
            config=config,
            status=status,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def delete_subscription(
        self, space_id: str, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Deletes a subscription configuration.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_subscriptions.delete_subscription(
            space_id="spaceId",
            subscription_id="subscriptionId",
        )
        """
        _response = self._raw_client.delete_subscription(space_id, subscription_id, request_options=request_options)
        return _response.data


class AsyncManageSubscriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageSubscriptionsClient
        """
        return self._raw_client

    async def get_subscriptions(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Gets a list of all subscription for a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            The list of subscriptions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_subscriptions.get_subscriptions(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscriptions(space_id, request_options=request_options)
        return _response.data

    async def post_subscription(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        destination: typing.Optional[str] = OMIT,
        config: typing.Optional[SubscriptionConfig] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        filter: typing.Optional[SubscriptionFilters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        Creates a subscription.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The uniques identifier for the subscription.

        source : typing.Optional[str]
            The source for the subscribed notification (usually the space).

        destination : typing.Optional[str]
            The destination for the subscribed notification.

        config : typing.Optional[SubscriptionConfig]

        status : typing.Optional[SubscriptionStatus]
            The status of the subscription.

        filter : typing.Optional[SubscriptionFilters]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SubscriptionConfig, SubscriptionConfigType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_subscriptions.post_subscription(
                space_id="spaceId",
                id="my-subscription-id",
                destination="string",
                config=SubscriptionConfig(
                    type=SubscriptionConfigType.PER_FEATURE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_subscription(
            space_id,
            id=id,
            source=source,
            destination=destination,
            config=config,
            status=status,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def get_subscription(
        self, space_id: str, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Returns the subscription definition

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_subscriptions.get_subscription(
                space_id="spaceId",
                subscription_id="subscriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscription(space_id, subscription_id, request_options=request_options)
        return _response.data

    async def put_subscription(
        self,
        space_id: str,
        subscription_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        destination: typing.Optional[str] = OMIT,
        config: typing.Optional[SubscriptionConfig] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        filter: typing.Optional[SubscriptionFilters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        Creates or replaces a subscription to a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        id : typing.Optional[str]
            The uniques identifier for the subscription.

        source : typing.Optional[str]
            The source for the subscribed notification (usually the space).

        destination : typing.Optional[str]
            The destination for the subscribed notification.

        config : typing.Optional[SubscriptionConfig]

        status : typing.Optional[SubscriptionStatus]
            The status of the subscription.

        filter : typing.Optional[SubscriptionFilters]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SubscriptionConfig, SubscriptionConfigType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_subscriptions.put_subscription(
                space_id="spaceId",
                subscription_id="subscriptionId",
                id="my-subscription-id",
                destination="string",
                config=SubscriptionConfig(
                    type=SubscriptionConfigType.PER_FEATURE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_subscription(
            space_id,
            subscription_id,
            id=id,
            source=source,
            destination=destination,
            config=config,
            status=status,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def delete_subscription(
        self, space_id: str, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subscription:
        """
        Deletes a subscription configuration.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        subscription_id : str
            The unique identifier of the subscription.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            The subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_subscriptions.delete_subscription(
                space_id="spaceId",
                subscription_id="subscriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_subscription(
            space_id, subscription_id, request_options=request_options
        )
        return _response.data
