

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPublishersClient, RawPublishersClient
from .types.get_alert_publishers_default_alert_system_user_id_response_item import (
    GetAlertPublishersDefaultAlertSystemUserIdResponseItem,
)
from .types.get_alert_publishers_response_item import GetAlertPublishersResponseItem
from .types.put_alert_publishers_default_alert_system_user_id_publisher_type_id_request_body_item import (
    PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem,
)
from .types.put_alert_publishers_default_alert_system_user_id_publisher_type_id_response_item import (
    PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem,
)


OMIT = typing.cast(typing.Any, ...)


class PublishersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPublishersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPublishersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPublishersClient
        """
        return self._raw_client

    def retrieve_publisher_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertPublishersResponseItem]:
        """
        Retrieves a list of publishers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertPublishersResponseItem]
            A JSON document containing an array of publisher types, conforming to the publisher-type schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publishers.retrieve_publisher_types()
        """
        _response = self._raw_client.retrieve_publisher_types(request_options=request_options)
        return _response.data

    def retrieve_publisher_type_defaults_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]
            A JSON document, containing an array of publisher-type-default objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publishers.retrieve_publisher_type_defaults_for_user(
            alert_system="alert_system",
            user_id="user_id",
        )
        """
        _response = self._raw_client.retrieve_publisher_type_defaults_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data

    def save_publisher_type_defaults_for_user(
        self,
        alert_system: str,
        user_id: str,
        publisher_type_id: int,
        *,
        request: typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]:
        """
        Updates default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        publisher_type_id : int
            The publisher type to change.

        request : typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]
            A JSON document, containing the updated publisher-type-default

        Examples
        --------
        from fern.publishers import (
            PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publishers.save_publisher_type_defaults_for_user(
            alert_system="alert_system",
            user_id="user_id",
            publisher_type_id=1,
            request=[
                PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem()
            ],
        )
        """
        _response = self._raw_client.save_publisher_type_defaults_for_user(
            alert_system, user_id, publisher_type_id, request=request, request_options=request_options
        )
        return _response.data


class AsyncPublishersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPublishersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPublishersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPublishersClient
        """
        return self._raw_client

    async def retrieve_publisher_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertPublishersResponseItem]:
        """
        Retrieves a list of publishers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertPublishersResponseItem]
            A JSON document containing an array of publisher types, conforming to the publisher-type schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publishers.retrieve_publisher_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_publisher_types(request_options=request_options)
        return _response.data

    async def retrieve_publisher_type_defaults_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]
            A JSON document, containing an array of publisher-type-default objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publishers.retrieve_publisher_type_defaults_for_user(
                alert_system="alert_system",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_publisher_type_defaults_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data

    async def save_publisher_type_defaults_for_user(
        self,
        alert_system: str,
        user_id: str,
        publisher_type_id: int,
        *,
        request: typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]:
        """
        Updates default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        publisher_type_id : int
            The publisher type to change.

        request : typing.Sequence[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]
            A JSON document, containing the updated publisher-type-default

        Examples
        --------
        import asyncio

        from fern.publishers import (
            PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publishers.save_publisher_type_defaults_for_user(
                alert_system="alert_system",
                user_id="user_id",
                publisher_type_id=1,
                request=[
                    PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem()
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_publisher_type_defaults_for_user(
            alert_system, user_id, publisher_type_id, request=request, request_options=request_options
        )
        return _response.data
