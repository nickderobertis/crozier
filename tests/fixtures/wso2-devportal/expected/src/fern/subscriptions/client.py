

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.additional_subscription_info_list import AdditionalSubscriptionInfoList
from ..types.api_info import ApiInfo
from ..types.application_info import ApplicationInfo
from ..types.subscription import Subscription
from ..types.subscription_list import SubscriptionList
from ..types.subscription_status import SubscriptionStatus
from ..types.workflow_response import WorkflowResponse
from .raw_client import AsyncRawSubscriptionsClient, RawSubscriptionsClient


OMIT = typing.cast(typing.Any, ...)


class SubscriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubscriptionsClient
        """
        return self._raw_client

    def get_all_subscriptions(
        self,
        *,
        organization_id: str,
        api_id: typing.Optional[str] = None,
        application_id: typing.Optional[str] = None,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionList:
        """
        This operation can be used to retrieve a list of subscriptions of the user associated with the provided access token. This operation is capable of

        1. Retrieving applications which are subscribed to a specific API.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?apiId=c43a325c-260b-4302-81cb-768eafaa3aed`

        2. Retrieving APIs which are subscribed by a specific application.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?applicationId=c43a325c-260b-4302-81cb-768eafaa3aed`

        **IMPORTANT:**
        * It is mandatory to provide either **apiId** or **applicationId**.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionList
            OK.
            Subscription list returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.get_all_subscriptions(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_subscriptions(
            organization_id=organization_id,
            api_id=api_id,
            application_id=application_id,
            group_id=group_id,
            offset=offset,
            limit=limit,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def add_a_new_subscription(
        self,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to add a new subscription providing the id of the API and the application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.add_a_new_subscription(
            organization_id="organizationId",
            application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
            api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
            throttling_policy="Unlimited",
        )
        """
        _response = self._raw_client.add_a_new_subscription(
            organization_id=organization_id,
            application_id=application_id,
            throttling_policy=throttling_policy,
            wso2tenant=wso2tenant,
            subscription_id=subscription_id,
            api_id=api_id,
            api_info=api_info,
            application_info=application_info,
            requested_throttling_policy=requested_throttling_policy,
            status=status,
            redirection_params=redirection_params,
            request_options=request_options,
        )
        return _response.data

    def add_new_subscriptions(
        self,
        *,
        organization_id: str,
        request: typing.Sequence[Subscription],
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Subscription]:
        """
        This operation can be used to add a new subscriptions providing the ids of the APIs and the applications.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request : typing.Sequence[Subscription]

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Subscription]
            OK.
            Successful response with the newly created objects as entity in the body.

        Examples
        --------
        from fern import FernApi, Subscription

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.add_new_subscriptions(
            organization_id="organizationId",
            request=[
                Subscription(
                    application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
                    api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
                    throttling_policy="Unlimited",
                ),
                Subscription(
                    application_id="67543be9-e29c-4ba2-7856-d922a5bd6c4d",
                    api_id="abcff4cf-24c5-4298-a7b4-39a1f7896693",
                    throttling_policy="Bronze",
                ),
            ],
        )
        """
        _response = self._raw_client.add_new_subscriptions(
            organization_id=organization_id, request=request, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    def get_additional_info_of_api_subscriptions(
        self,
        api_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdditionalSubscriptionInfoList:
        """
        This operation can be used to retrieve all additional Information of subscriptions attached to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdditionalSubscriptionInfoList
            OK.
            Types and fields returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.get_additional_info_of_api_subscriptions(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_additional_info_of_api_subscriptions(
            api_id,
            organization_id=organization_id,
            group_id=group_id,
            offset=offset,
            limit=limit,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def get_details_of_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to get details of a single subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            OK.
            Subscription returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.get_details_of_a_subscription(
            subscription_id="subscriptionId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_details_of_a_subscription(
            subscription_id,
            organization_id=organization_id,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def update_existing_subscription(
        self,
        subscription_id_: str,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to update a subscription providing the subscription id, api id, application Id, status and updated throttling policy tier.

        Parameters
        ----------
        subscription_id_ : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            Subscription Updated.
            Successful response with the updated object as entity in the body.
            Location header contains URL of newly updates entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.update_existing_subscription(
            subscription_id_="subscriptionId",
            organization_id="organizationId",
            application_id="b3ade481-30b0-4b38-9a67-498a40873a6d",
            throttling_policy="Unlimited",
        )
        """
        _response = self._raw_client.update_existing_subscription(
            subscription_id_,
            organization_id=organization_id,
            application_id=application_id,
            throttling_policy=throttling_policy,
            wso2tenant=wso2tenant,
            subscription_id=subscription_id,
            api_id=api_id,
            api_info=api_info,
            application_info=application_info,
            requested_throttling_policy=requested_throttling_policy,
            status=status,
            redirection_params=redirection_params,
            request_options=request_options,
        )
        return _response.data

    def remove_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponse:
        """
        This operation can be used to remove a subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponse
            Accepted.
            The request has been accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subscriptions.remove_a_subscription(
            subscription_id="subscriptionId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.remove_a_subscription(
            subscription_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data


class AsyncSubscriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubscriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubscriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubscriptionsClient
        """
        return self._raw_client

    async def get_all_subscriptions(
        self,
        *,
        organization_id: str,
        api_id: typing.Optional[str] = None,
        application_id: typing.Optional[str] = None,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriptionList:
        """
        This operation can be used to retrieve a list of subscriptions of the user associated with the provided access token. This operation is capable of

        1. Retrieving applications which are subscribed to a specific API.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?apiId=c43a325c-260b-4302-81cb-768eafaa3aed`

        2. Retrieving APIs which are subscribed by a specific application.
        `GET https://localhost:9443/api/am/devportal/v2/subscriptions?applicationId=c43a325c-260b-4302-81cb-768eafaa3aed`

        **IMPORTANT:**
        * It is mandatory to provide either **apiId** or **applicationId**.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriptionList
            OK.
            Subscription list returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.get_all_subscriptions(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_subscriptions(
            organization_id=organization_id,
            api_id=api_id,
            application_id=application_id,
            group_id=group_id,
            offset=offset,
            limit=limit,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def add_a_new_subscription(
        self,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to add a new subscription providing the id of the API and the application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.add_a_new_subscription(
                organization_id="organizationId",
                application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
                api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
                throttling_policy="Unlimited",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_a_new_subscription(
            organization_id=organization_id,
            application_id=application_id,
            throttling_policy=throttling_policy,
            wso2tenant=wso2tenant,
            subscription_id=subscription_id,
            api_id=api_id,
            api_info=api_info,
            application_info=application_info,
            requested_throttling_policy=requested_throttling_policy,
            status=status,
            redirection_params=redirection_params,
            request_options=request_options,
        )
        return _response.data

    async def add_new_subscriptions(
        self,
        *,
        organization_id: str,
        request: typing.Sequence[Subscription],
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Subscription]:
        """
        This operation can be used to add a new subscriptions providing the ids of the APIs and the applications.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request : typing.Sequence[Subscription]

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Subscription]
            OK.
            Successful response with the newly created objects as entity in the body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Subscription

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.add_new_subscriptions(
                organization_id="organizationId",
                request=[
                    Subscription(
                        application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
                        api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
                        throttling_policy="Unlimited",
                    ),
                    Subscription(
                        application_id="67543be9-e29c-4ba2-7856-d922a5bd6c4d",
                        api_id="abcff4cf-24c5-4298-a7b4-39a1f7896693",
                        throttling_policy="Bronze",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_new_subscriptions(
            organization_id=organization_id, request=request, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    async def get_additional_info_of_api_subscriptions(
        self,
        api_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdditionalSubscriptionInfoList:
        """
        This operation can be used to retrieve all additional Information of subscriptions attached to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdditionalSubscriptionInfoList
            OK.
            Types and fields returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.get_additional_info_of_api_subscriptions(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_additional_info_of_api_subscriptions(
            api_id,
            organization_id=organization_id,
            group_id=group_id,
            offset=offset,
            limit=limit,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def get_details_of_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to get details of a single subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            OK.
            Subscription returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.get_details_of_a_subscription(
                subscription_id="subscriptionId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_of_a_subscription(
            subscription_id,
            organization_id=organization_id,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def update_existing_subscription(
        self,
        subscription_id_: str,
        *,
        organization_id: str,
        application_id: str,
        throttling_policy: str,
        wso2tenant: typing.Optional[str] = None,
        subscription_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        api_info: typing.Optional[ApiInfo] = OMIT,
        application_info: typing.Optional[ApplicationInfo] = OMIT,
        requested_throttling_policy: typing.Optional[str] = OMIT,
        status: typing.Optional[SubscriptionStatus] = OMIT,
        redirection_params: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subscription:
        """
        This operation can be used to update a subscription providing the subscription id, api id, application Id, status and updated throttling policy tier.

        Parameters
        ----------
        subscription_id_ : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : str
            The UUID of the application

        throttling_policy : str

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        subscription_id : typing.Optional[str]
            The UUID of the subscription

        api_id : typing.Optional[str]
            The unique identifier of the API.

        api_info : typing.Optional[ApiInfo]

        application_info : typing.Optional[ApplicationInfo]

        requested_throttling_policy : typing.Optional[str]

        status : typing.Optional[SubscriptionStatus]

        redirection_params : typing.Optional[str]
            A url and other parameters the subscriber can be redirected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subscription
            Subscription Updated.
            Successful response with the updated object as entity in the body.
            Location header contains URL of newly updates entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.update_existing_subscription(
                subscription_id_="subscriptionId",
                organization_id="organizationId",
                application_id="b3ade481-30b0-4b38-9a67-498a40873a6d",
                throttling_policy="Unlimited",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_existing_subscription(
            subscription_id_,
            organization_id=organization_id,
            application_id=application_id,
            throttling_policy=throttling_policy,
            wso2tenant=wso2tenant,
            subscription_id=subscription_id,
            api_id=api_id,
            api_info=api_info,
            application_info=application_info,
            requested_throttling_policy=requested_throttling_policy,
            status=status,
            redirection_params=redirection_params,
            request_options=request_options,
        )
        return _response.data

    async def remove_a_subscription(
        self,
        subscription_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponse:
        """
        This operation can be used to remove a subscription.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponse
            Accepted.
            The request has been accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subscriptions.remove_a_subscription(
                subscription_id="subscriptionId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_a_subscription(
            subscription_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data
