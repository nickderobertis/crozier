

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.throttling_policy import ThrottlingPolicy
from ..types.throttling_policy_list import ThrottlingPolicyList
from .raw_client import AsyncRawThrottlingPoliciesClient, RawThrottlingPoliciesClient
from .types.get_throttling_policies_policy_level_policy_id_request_policy_level import (
    GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
)
from .types.get_throttling_policies_policy_level_request_policy_level import (
    GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
)


class ThrottlingPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawThrottlingPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawThrottlingPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawThrottlingPoliciesClient
        """
        return self._raw_client

    def get_all_available_throttling_policies(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThrottlingPolicyList:
        """
        This operation can be used to get all available application or subscription level throttling policies

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelRequestPolicyLevel
            List Application or Subscription type thro.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThrottlingPolicyList
            OK.
            List of throttling policies returned.

        Examples
        --------
        from fern.throttling_policies import (
            GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.throttling_policies.get_all_available_throttling_policies(
            policy_level=GetThrottlingPoliciesPolicyLevelRequestPolicyLevel.APPLICATION,
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_available_throttling_policies(
            policy_level,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            if_none_match=if_none_match,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    def get_details_of_a_throttling_policy(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        policy_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThrottlingPolicy:
        """
        This operation can be used to retrieve details of a single throttling policy by specifying the policy level and policy name.

        `X-WSO2-Tenant` header can be used to retrive throttling policy that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel
            List Application or Subscription type thro.

        policy_id : str
            The name of the policy

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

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
        ThrottlingPolicy
            OK.
            Throttling Policy returned

        Examples
        --------
        from fern.throttling_policies import (
            GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.throttling_policies.get_details_of_a_throttling_policy(
            policy_level=GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel.APPLICATION,
            policy_id="policyId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_details_of_a_throttling_policy(
            policy_level,
            policy_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data


class AsyncThrottlingPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawThrottlingPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawThrottlingPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawThrottlingPoliciesClient
        """
        return self._raw_client

    async def get_all_available_throttling_policies(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThrottlingPolicyList:
        """
        This operation can be used to get all available application or subscription level throttling policies

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelRequestPolicyLevel
            List Application or Subscription type thro.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThrottlingPolicyList
            OK.
            List of throttling policies returned.

        Examples
        --------
        import asyncio

        from fern.throttling_policies import (
            GetThrottlingPoliciesPolicyLevelRequestPolicyLevel,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.throttling_policies.get_all_available_throttling_policies(
                policy_level=GetThrottlingPoliciesPolicyLevelRequestPolicyLevel.APPLICATION,
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_available_throttling_policies(
            policy_level,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            if_none_match=if_none_match,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    async def get_details_of_a_throttling_policy(
        self,
        policy_level: GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        policy_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThrottlingPolicy:
        """
        This operation can be used to retrieve details of a single throttling policy by specifying the policy level and policy name.

        `X-WSO2-Tenant` header can be used to retrive throttling policy that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        policy_level : GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel
            List Application or Subscription type thro.

        policy_id : str
            The name of the policy

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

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
        ThrottlingPolicy
            OK.
            Throttling Policy returned

        Examples
        --------
        import asyncio

        from fern.throttling_policies import (
            GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.throttling_policies.get_details_of_a_throttling_policy(
                policy_level=GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel.APPLICATION,
                policy_id="policyId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_of_a_throttling_policy(
            policy_level,
            policy_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data
