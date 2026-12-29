

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.advanced_throttle_policy import AdvancedThrottlePolicy
from ..types.advanced_throttle_policy_list import AdvancedThrottlePolicyList
from ..types.conditional_group import ConditionalGroup
from ..types.throttle_limit import ThrottleLimit
from .raw_client import AsyncRawAdvancedPoliciesClient, RawAdvancedPoliciesClient


OMIT = typing.cast(typing.Any, ...)


class AdvancedPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdvancedPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdvancedPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdvancedPoliciesClient
        """
        return self._raw_client

    def get_all_advanced_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicyList:
        """
        Get all Advanced level throttle policies

        Parameters
        ----------
        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicyList
            OK.
            Policies returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.advanced_policies.get_all_advanced_level_throttle_policies()
        """
        _response = self._raw_client.get_all_advanced_level_throttle_policies(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def add_an_advanced_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        conditional_groups: typing.Optional[typing.Sequence[ConditionalGroup]] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Add an Advanced level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        conditional_groups : typing.Optional[typing.Sequence[ConditionalGroup]]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi, ThrottleLimit, ThrottleLimitType

        client = FernApi()
        client.advanced_policies.add_an_advanced_level_throttle_policy(
            policy_name="policyName",
            default_limit=ThrottleLimit(
                time_unit="timeUnit",
                type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                unit_time=1,
            ),
        )
        """
        _response = self._raw_client.add_an_advanced_level_throttle_policy(
            default_limit=default_limit,
            policy_name=policy_name,
            conditional_groups=conditional_groups,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    def retrieve_an_advanced_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Retrieve a Advanced Policy providing the policy name.

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            OK.
            Policy returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.advanced_policies.retrieve_an_advanced_policy(
            policy_id="policyId",
        )
        """
        _response = self._raw_client.retrieve_an_advanced_policy(
            policy_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def update_an_advanced_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        conditional_groups: typing.Optional[typing.Sequence[ConditionalGroup]] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Update an Advanced level throttle policy

        Parameters
        ----------
        policy_id_ : str
            Thorttle policy UUID

        default_limit : ThrottleLimit

        policy_name : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        conditional_groups : typing.Optional[typing.Sequence[ConditionalGroup]]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            OK.
            Policy updated.

        Examples
        --------
        from fern import FernApi, ThrottleLimit, ThrottleLimitType

        client = FernApi()
        client.advanced_policies.update_an_advanced_level_throttle_policy(
            policy_id_="policyId",
            policy_name="policyName",
            default_limit=ThrottleLimit(
                time_unit="timeUnit",
                type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                unit_time=1,
            ),
        )
        """
        _response = self._raw_client.update_an_advanced_level_throttle_policy(
            policy_id_,
            default_limit=default_limit,
            policy_name=policy_name,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            conditional_groups=conditional_groups,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    def delete_an_advanced_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an Advanced level throttle policy

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.advanced_policies.delete_an_advanced_level_throttle_policy(
            policy_id="policyId",
        )
        """
        _response = self._raw_client.delete_an_advanced_level_throttle_policy(
            policy_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data


class AsyncAdvancedPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdvancedPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdvancedPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdvancedPoliciesClient
        """
        return self._raw_client

    async def get_all_advanced_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicyList:
        """
        Get all Advanced level throttle policies

        Parameters
        ----------
        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicyList
            OK.
            Policies returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.advanced_policies.get_all_advanced_level_throttle_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_advanced_level_throttle_policies(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def add_an_advanced_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        conditional_groups: typing.Optional[typing.Sequence[ConditionalGroup]] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Add an Advanced level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        conditional_groups : typing.Optional[typing.Sequence[ConditionalGroup]]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ThrottleLimit, ThrottleLimitType

        client = AsyncFernApi()


        async def main() -> None:
            await client.advanced_policies.add_an_advanced_level_throttle_policy(
                policy_name="policyName",
                default_limit=ThrottleLimit(
                    time_unit="timeUnit",
                    type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                    unit_time=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_an_advanced_level_throttle_policy(
            default_limit=default_limit,
            policy_name=policy_name,
            conditional_groups=conditional_groups,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_an_advanced_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Retrieve a Advanced Policy providing the policy name.

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            OK.
            Policy returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.advanced_policies.retrieve_an_advanced_policy(
                policy_id="policyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_an_advanced_policy(
            policy_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def update_an_advanced_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        conditional_groups: typing.Optional[typing.Sequence[ConditionalGroup]] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdvancedThrottlePolicy:
        """
        Update an Advanced level throttle policy

        Parameters
        ----------
        policy_id_ : str
            Thorttle policy UUID

        default_limit : ThrottleLimit

        policy_name : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        conditional_groups : typing.Optional[typing.Sequence[ConditionalGroup]]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdvancedThrottlePolicy
            OK.
            Policy updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ThrottleLimit, ThrottleLimitType

        client = AsyncFernApi()


        async def main() -> None:
            await client.advanced_policies.update_an_advanced_level_throttle_policy(
                policy_id_="policyId",
                policy_name="policyName",
                default_limit=ThrottleLimit(
                    time_unit="timeUnit",
                    type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                    unit_time=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_advanced_level_throttle_policy(
            policy_id_,
            default_limit=default_limit,
            policy_name=policy_name,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            conditional_groups=conditional_groups,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_an_advanced_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an Advanced level throttle policy

        Parameters
        ----------
        policy_id : str
            Thorttle policy UUID

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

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
            await client.advanced_policies.delete_an_advanced_level_throttle_policy(
                policy_id="policyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_advanced_level_throttle_policy(
            policy_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data
