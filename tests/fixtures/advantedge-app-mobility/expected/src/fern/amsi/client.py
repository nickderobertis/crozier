

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app_termination_notification_links import AppTerminationNotificationLinks
from ..types.inline_subscription import InlineSubscription
from ..types.operation_action_type import OperationActionType
from ..types.registration_info import RegistrationInfo
from ..types.registration_info_device_information import RegistrationInfoDeviceInformation
from ..types.registration_info_service_consumer_id import RegistrationInfoServiceConsumerId
from ..types.subscription_link_list import SubscriptionLinkList
from .raw_client import AsyncRawAmsiClient, RawAmsiClient


OMIT = typing.cast(typing.Any, ...)


class AmsiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAmsiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAmsiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAmsiClient
        """
        return self._raw_client

    def app_mobility_service_get(
        self,
        *,
        filter: typing.Optional[str] = None,
        all_fields: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        exclude_fields: typing.Optional[str] = None,
        exclude_default: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RegistrationInfo]:
        """
         Retrieve information about the registered application mobility service.

        Parameters
        ----------
        filter : typing.Optional[str]
            Attribute-based filtering parameters according to ETSI GS MEC 011

        all_fields : typing.Optional[str]
            Include all complex attributes in the response.

        fields : typing.Optional[str]
            Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 011

        exclude_fields : typing.Optional[str]
            Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 011

        exclude_default : typing.Optional[str]
            Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegistrationInfo]
            Contains in an array the representations of zero or more application mobility services.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.amsi.app_mobility_service_get()
        """
        _response = self._raw_client.app_mobility_service_get(
            filter=filter,
            all_fields=all_fields,
            fields=fields,
            exclude_fields=exclude_fields,
            exclude_default=exclude_default,
            request_options=request_options,
        )
        return _response.data

    def app_mobility_service_post(
        self,
        *,
        service_consumer_id: RegistrationInfoServiceConsumerId,
        app_mobility_service_id: typing.Optional[str] = OMIT,
        device_information: typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]] = OMIT,
        expiry_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegistrationInfo:
        """
        Create a new application mobility service for the service requester.

        Parameters
        ----------
        service_consumer_id : RegistrationInfoServiceConsumerId

        app_mobility_service_id : typing.Optional[str]
            The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.

        device_information : typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]]
            If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.

        expiry_time : typing.Optional[int]
            If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Successful response for application mobility service creation

        Examples
        --------
        from fern import FernApi, RegistrationInfoServiceConsumerId

        client = FernApi()
        client.amsi.app_mobility_service_post(
            service_consumer_id=RegistrationInfoServiceConsumerId(),
        )
        """
        _response = self._raw_client.app_mobility_service_post(
            service_consumer_id=service_consumer_id,
            app_mobility_service_id=app_mobility_service_id,
            device_information=device_information,
            expiry_time=expiry_time,
            request_options=request_options,
        )
        return _response.data

    def app_mobility_service_by_id_get(
        self, app_mobility_service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationInfo:
        """
        Retrieve information about this individual application mobility service

        Parameters
        ----------
        app_mobility_service_id : str
            It uniquely identifies the created individual application mobility service

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Contains a representation of the application mobility service.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.amsi.app_mobility_service_by_id_get(
            app_mobility_service_id="appMobilityServiceId",
        )
        """
        _response = self._raw_client.app_mobility_service_by_id_get(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    def app_mobility_service_by_id_put(
        self,
        app_mobility_service_id_: str,
        *,
        service_consumer_id: RegistrationInfoServiceConsumerId,
        app_mobility_service_id: typing.Optional[str] = OMIT,
        device_information: typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]] = OMIT,
        expiry_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegistrationInfo:
        """
         update the existing individual application mobility service

        Parameters
        ----------
        app_mobility_service_id_ : str
            It uniquely identifies the created individual application mobility service

        service_consumer_id : RegistrationInfoServiceConsumerId

        app_mobility_service_id : typing.Optional[str]
            The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.

        device_information : typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]]
            If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.

        expiry_time : typing.Optional[int]
            If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Contains a data type describing the updated application mobility service.

        Examples
        --------
        from fern import FernApi, RegistrationInfoServiceConsumerId

        client = FernApi()
        client.amsi.app_mobility_service_by_id_put(
            app_mobility_service_id_="appMobilityServiceId",
            service_consumer_id=RegistrationInfoServiceConsumerId(),
        )
        """
        _response = self._raw_client.app_mobility_service_by_id_put(
            app_mobility_service_id_,
            service_consumer_id=service_consumer_id,
            app_mobility_service_id=app_mobility_service_id,
            device_information=device_information,
            expiry_time=expiry_time,
            request_options=request_options,
        )
        return _response.data

    def app_mobility_service_by_id_delete(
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
        client.amsi.app_mobility_service_by_id_delete(
            app_mobility_service_id="appMobilityServiceId",
        )
        """
        _response = self._raw_client.app_mobility_service_by_id_delete(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    def sub_get(
        self, *, subscription_type: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SubscriptionLinkList:
        """
        Retrieve information about the subscriptions for this requestor.

        Parameters
        ----------
        subscription_type : str
            Query parameter to filter on a specific subscription type. Permitted values: mobility_proc or adj_app_info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionLinkList
            Contains  the list of links to requestor subscriptions.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.amsi.sub_get(
            subscription_type="subscriptionType",
        )
        """
        _response = self._raw_client.sub_get(subscription_type=subscription_type, request_options=request_options)
        return _response.data

    def sub_post(
        self, *, request: InlineSubscription, request_options: typing.Optional[RequestOptions] = None
    ) -> InlineSubscription:
        """
        Create a new subscription to Application Mobility Service notifications.

        Parameters
        ----------
        request : InlineSubscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            Created subscription is described using the appropriate data type

        Examples
        --------
        from fern import (
            FernApi,
            MobilityProcedureSubscription,
            MobilityProcedureSubscriptionFilterCriteria,
            SubscriptionType,
        )

        client = FernApi()
        client.amsi.sub_post(
            request=MobilityProcedureSubscription(
                filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
                subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
            ),
        )
        """
        _response = self._raw_client.sub_post(request=request, request_options=request_options)
        return _response.data

    def sub_by_id_get(
        self, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InlineSubscription:
        """
        Retrieve information about this subscription.

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            A response body containing data type describing the specific RNI event subscription

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.amsi.sub_by_id_get(
            subscription_id="subscriptionId",
        )
        """
        _response = self._raw_client.sub_by_id_get(subscription_id, request_options=request_options)
        return _response.data

    def sub_by_id_put(
        self,
        subscription_id: str,
        *,
        request: InlineSubscription,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InlineSubscription:
        """
        update the existing individual subscription.

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

        request : InlineSubscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            a response body containing data type describing the updated subscription

        Examples
        --------
        from fern import (
            FernApi,
            MobilityProcedureSubscription,
            MobilityProcedureSubscriptionFilterCriteria,
            SubscriptionType,
        )

        client = FernApi()
        client.amsi.sub_by_id_put(
            subscription_id="subscriptionId",
            request=MobilityProcedureSubscription(
                filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
                subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
            ),
        )
        """
        _response = self._raw_client.sub_by_id_put(subscription_id, request=request, request_options=request_options)
        return _response.data

    def sub_by_id_delete(
        self, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        cancel the existing individual subscription

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.amsi.sub_by_id_delete(
            subscription_id="subscriptionId",
        )
        """
        _response = self._raw_client.sub_by_id_delete(subscription_id, request_options=request_options)
        return _response.data

    def mec011app_termination_post(
        self,
        *,
        notification_type: str,
        operation_action: OperationActionType,
        max_graceful_timeout: int,
        links: AppTerminationNotificationLinks,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Terminates itself.

        Parameters
        ----------
        notification_type : str
            Shall be set to AppTerminationNotification.

        operation_action : OperationActionType

        max_graceful_timeout : int
            Maximum timeout value in seconds for graceful termination or graceful stop of an application instance.

        links : AppTerminationNotificationLinks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AppTerminationNotificationLinks,
            FernApi,
            LinkType,
            OperationActionType,
        )

        client = FernApi()
        client.amsi.mec011app_termination_post(
            notification_type="AppTerminationNotification",
            operation_action=OperationActionType.TERMINATING,
            max_graceful_timeout=10,
            links=AppTerminationNotificationLinks(
                subscription=LinkType(
                    href="href",
                ),
            ),
        )
        """
        _response = self._raw_client.mec011app_termination_post(
            notification_type=notification_type,
            operation_action=operation_action,
            max_graceful_timeout=max_graceful_timeout,
            links=links,
            request_options=request_options,
        )
        return _response.data


class AsyncAmsiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAmsiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAmsiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAmsiClient
        """
        return self._raw_client

    async def app_mobility_service_get(
        self,
        *,
        filter: typing.Optional[str] = None,
        all_fields: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        exclude_fields: typing.Optional[str] = None,
        exclude_default: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RegistrationInfo]:
        """
         Retrieve information about the registered application mobility service.

        Parameters
        ----------
        filter : typing.Optional[str]
            Attribute-based filtering parameters according to ETSI GS MEC 011

        all_fields : typing.Optional[str]
            Include all complex attributes in the response.

        fields : typing.Optional[str]
            Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 011

        exclude_fields : typing.Optional[str]
            Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 011

        exclude_default : typing.Optional[str]
            Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegistrationInfo]
            Contains in an array the representations of zero or more application mobility services.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.app_mobility_service_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_get(
            filter=filter,
            all_fields=all_fields,
            fields=fields,
            exclude_fields=exclude_fields,
            exclude_default=exclude_default,
            request_options=request_options,
        )
        return _response.data

    async def app_mobility_service_post(
        self,
        *,
        service_consumer_id: RegistrationInfoServiceConsumerId,
        app_mobility_service_id: typing.Optional[str] = OMIT,
        device_information: typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]] = OMIT,
        expiry_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegistrationInfo:
        """
        Create a new application mobility service for the service requester.

        Parameters
        ----------
        service_consumer_id : RegistrationInfoServiceConsumerId

        app_mobility_service_id : typing.Optional[str]
            The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.

        device_information : typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]]
            If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.

        expiry_time : typing.Optional[int]
            If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Successful response for application mobility service creation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RegistrationInfoServiceConsumerId

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.app_mobility_service_post(
                service_consumer_id=RegistrationInfoServiceConsumerId(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_post(
            service_consumer_id=service_consumer_id,
            app_mobility_service_id=app_mobility_service_id,
            device_information=device_information,
            expiry_time=expiry_time,
            request_options=request_options,
        )
        return _response.data

    async def app_mobility_service_by_id_get(
        self, app_mobility_service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationInfo:
        """
        Retrieve information about this individual application mobility service

        Parameters
        ----------
        app_mobility_service_id : str
            It uniquely identifies the created individual application mobility service

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Contains a representation of the application mobility service.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.app_mobility_service_by_id_get(
                app_mobility_service_id="appMobilityServiceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_by_id_get(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    async def app_mobility_service_by_id_put(
        self,
        app_mobility_service_id_: str,
        *,
        service_consumer_id: RegistrationInfoServiceConsumerId,
        app_mobility_service_id: typing.Optional[str] = OMIT,
        device_information: typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]] = OMIT,
        expiry_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegistrationInfo:
        """
         update the existing individual application mobility service

        Parameters
        ----------
        app_mobility_service_id_ : str
            It uniquely identifies the created individual application mobility service

        service_consumer_id : RegistrationInfoServiceConsumerId

        app_mobility_service_id : typing.Optional[str]
            The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.

        device_information : typing.Optional[typing.Sequence[RegistrationInfoDeviceInformation]]
            If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.

        expiry_time : typing.Optional[int]
            If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationInfo
            Contains a data type describing the updated application mobility service.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RegistrationInfoServiceConsumerId

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.app_mobility_service_by_id_put(
                app_mobility_service_id_="appMobilityServiceId",
                service_consumer_id=RegistrationInfoServiceConsumerId(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_by_id_put(
            app_mobility_service_id_,
            service_consumer_id=service_consumer_id,
            app_mobility_service_id=app_mobility_service_id,
            device_information=device_information,
            expiry_time=expiry_time,
            request_options=request_options,
        )
        return _response.data

    async def app_mobility_service_by_id_delete(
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
            await client.amsi.app_mobility_service_by_id_delete(
                app_mobility_service_id="appMobilityServiceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_mobility_service_by_id_delete(
            app_mobility_service_id, request_options=request_options
        )
        return _response.data

    async def sub_get(
        self, *, subscription_type: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SubscriptionLinkList:
        """
        Retrieve information about the subscriptions for this requestor.

        Parameters
        ----------
        subscription_type : str
            Query parameter to filter on a specific subscription type. Permitted values: mobility_proc or adj_app_info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionLinkList
            Contains  the list of links to requestor subscriptions.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.sub_get(
                subscription_type="subscriptionType",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sub_get(subscription_type=subscription_type, request_options=request_options)
        return _response.data

    async def sub_post(
        self, *, request: InlineSubscription, request_options: typing.Optional[RequestOptions] = None
    ) -> InlineSubscription:
        """
        Create a new subscription to Application Mobility Service notifications.

        Parameters
        ----------
        request : InlineSubscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            Created subscription is described using the appropriate data type

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            MobilityProcedureSubscription,
            MobilityProcedureSubscriptionFilterCriteria,
            SubscriptionType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.sub_post(
                request=MobilityProcedureSubscription(
                    filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
                    subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sub_post(request=request, request_options=request_options)
        return _response.data

    async def sub_by_id_get(
        self, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InlineSubscription:
        """
        Retrieve information about this subscription.

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            A response body containing data type describing the specific RNI event subscription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.sub_by_id_get(
                subscription_id="subscriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sub_by_id_get(subscription_id, request_options=request_options)
        return _response.data

    async def sub_by_id_put(
        self,
        subscription_id: str,
        *,
        request: InlineSubscription,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InlineSubscription:
        """
        update the existing individual subscription.

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

        request : InlineSubscription

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InlineSubscription
            a response body containing data type describing the updated subscription

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            MobilityProcedureSubscription,
            MobilityProcedureSubscriptionFilterCriteria,
            SubscriptionType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.sub_by_id_put(
                subscription_id="subscriptionId",
                request=MobilityProcedureSubscription(
                    filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
                    subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sub_by_id_put(
            subscription_id, request=request, request_options=request_options
        )
        return _response.data

    async def sub_by_id_delete(
        self, subscription_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        cancel the existing individual subscription

        Parameters
        ----------
        subscription_id : str
            Refers to created subscription, where the AMS API allocates a unique resource name for this subscription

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
            await client.amsi.sub_by_id_delete(
                subscription_id="subscriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sub_by_id_delete(subscription_id, request_options=request_options)
        return _response.data

    async def mec011app_termination_post(
        self,
        *,
        notification_type: str,
        operation_action: OperationActionType,
        max_graceful_timeout: int,
        links: AppTerminationNotificationLinks,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Terminates itself.

        Parameters
        ----------
        notification_type : str
            Shall be set to AppTerminationNotification.

        operation_action : OperationActionType

        max_graceful_timeout : int
            Maximum timeout value in seconds for graceful termination or graceful stop of an application instance.

        links : AppTerminationNotificationLinks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AppTerminationNotificationLinks,
            AsyncFernApi,
            LinkType,
            OperationActionType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.amsi.mec011app_termination_post(
                notification_type="AppTerminationNotification",
                operation_action=OperationActionType.TERMINATING,
                max_graceful_timeout=10,
                links=AppTerminationNotificationLinks(
                    subscription=LinkType(
                        href="href",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mec011app_termination_post(
            notification_type=notification_type,
            operation_action=operation_action,
            max_graceful_timeout=max_graceful_timeout,
            links=links,
            request_options=request_options,
        )
        return _response.data
