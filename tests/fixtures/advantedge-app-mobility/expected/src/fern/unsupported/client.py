

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.adjacent_app_instance_info import AdjacentAppInstanceInfo
from ..types.inline_notification import InlineNotification
from .raw_client import AsyncRawUnsupportedClient, RawUnsupportedClient


OMIT = typing.cast(typing.Any, ...)


class UnsupportedClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUnsupportedClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUnsupportedClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUnsupportedClient
        """
        return self._raw_client

    def adj_app_inst_get(
        self,
        *,
        filter: typing.Optional[str] = None,
        all_fields: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        exclude_fields: typing.Optional[str] = None,
        exclude_default: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AdjacentAppInstanceInfo]:
        """
        Retrieve information about this subscription.

        Parameters
        ----------
        filter : typing.Optional[str]
            Attribute-based filtering parameters according to ETSI GS MEC 009

        all_fields : typing.Optional[str]
            Include all complex attributes in the response.

        fields : typing.Optional[str]
            Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 009

        exclude_fields : typing.Optional[str]
            Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 009

        exclude_default : typing.Optional[str]
            Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AdjacentAppInstanceInfo]
            A response body containing  zero or more adjacent application instances

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.unsupported.adj_app_inst_get()
        """
        _response = self._raw_client.adj_app_inst_get(
            filter=filter,
            all_fields=all_fields,
            fields=fields,
            exclude_fields=exclude_fields,
            exclude_default=exclude_default,
            request_options=request_options,
        )
        return _response.data

    def app_mobility_service_der_post(
        self, app_mobility_service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
         deregister the individual application mobility service

        Parameters
        ----------
        app_mobility_service_id : str
            It uniquely identifies the created individual application mobility service

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.unsupported.app_mobility_service_der_post(
            app_mobility_service_id="appMobilityServiceId",
        )
        """
        _response = self._raw_client.app_mobility_service_der_post(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    def notification_post(
        self, *, request: InlineNotification, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        delivers a notification from the AMS resource to the subscriber

        Parameters
        ----------
        request : InlineNotification

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AssociateId,
            FernApi,
            Link,
            LinkType,
            MobilityProcedureNotification,
            MobilityStatus,
        )

        client = FernApi()
        client.unsupported.notification_post(
            request=MobilityProcedureNotification(
                notification_type="notificationType",
                associate_id=[AssociateId()],
                mobility_status=MobilityStatus.INTERHOST_MOVEOUT_TRIGGERED,
                links=Link(
                    subscription=LinkType(
                        href="href",
                    ),
                ),
            ),
        )
        """
        _response = self._raw_client.notification_post(request=request, request_options=request_options)
        return _response.data


class AsyncUnsupportedClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUnsupportedClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUnsupportedClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUnsupportedClient
        """
        return self._raw_client

    async def adj_app_inst_get(
        self,
        *,
        filter: typing.Optional[str] = None,
        all_fields: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        exclude_fields: typing.Optional[str] = None,
        exclude_default: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AdjacentAppInstanceInfo]:
        """
        Retrieve information about this subscription.

        Parameters
        ----------
        filter : typing.Optional[str]
            Attribute-based filtering parameters according to ETSI GS MEC 009

        all_fields : typing.Optional[str]
            Include all complex attributes in the response.

        fields : typing.Optional[str]
            Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 009

        exclude_fields : typing.Optional[str]
            Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 009

        exclude_default : typing.Optional[str]
            Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AdjacentAppInstanceInfo]
            A response body containing  zero or more adjacent application instances

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.unsupported.adj_app_inst_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.adj_app_inst_get(
            filter=filter,
            all_fields=all_fields,
            fields=fields,
            exclude_fields=exclude_fields,
            exclude_default=exclude_default,
            request_options=request_options,
        )
        return _response.data

    async def app_mobility_service_der_post(
        self, app_mobility_service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
         deregister the individual application mobility service

        Parameters
        ----------
        app_mobility_service_id : str
            It uniquely identifies the created individual application mobility service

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
            await client.unsupported.app_mobility_service_der_post(
                app_mobility_service_id="appMobilityServiceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_der_post(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    async def notification_post(
        self, *, request: InlineNotification, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        delivers a notification from the AMS resource to the subscriber

        Parameters
        ----------
        request : InlineNotification

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AssociateId,
            AsyncFernApi,
            Link,
            LinkType,
            MobilityProcedureNotification,
            MobilityStatus,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.unsupported.notification_post(
                request=MobilityProcedureNotification(
                    notification_type="notificationType",
                    associate_id=[AssociateId()],
                    mobility_status=MobilityStatus.INTERHOST_MOVEOUT_TRIGGERED,
                    links=Link(
                        subscription=LinkType(
                            href="href",
                        ),
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.notification_post(request=request, request_options=request_options)
        return _response.data
