

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_throttle_policy import ApplicationThrottlePolicy
from ..types.application_throttle_policy_list import ApplicationThrottlePolicyList
from ..types.throttle_limit import ThrottleLimit
from .raw_client import AsyncRawApplicationPoliciesClient, RawApplicationPoliciesClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationPoliciesClient
        """
        return self._raw_client

    def get_all_application_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicyList:
        """
        Get all Application level throttle policies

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
        ApplicationThrottlePolicyList
            OK.
            Policies returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_policies.get_all_application_level_throttle_policies()
        """
        _response = self._raw_client.get_all_application_level_throttle_policies(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def add_an_application_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Add an Application level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationThrottlePolicy
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi, ThrottleLimit, ThrottleLimitType

        client = FernApi()
        client.application_policies.add_an_application_level_throttle_policy(
            policy_name="policyName",
            default_limit=ThrottleLimit(
                time_unit="timeUnit",
                type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                unit_time=1,
            ),
        )
        """
        _response = self._raw_client.add_an_application_level_throttle_policy(
            default_limit=default_limit,
            policy_name=policy_name,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    def retrieve_an_application_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Retrieve an Application Policy providing the policy name.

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
        ApplicationThrottlePolicy
            OK.
            Policy returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_policies.retrieve_an_application_policy(
            policy_id="policyId",
        )
        """
        _response = self._raw_client.retrieve_an_application_policy(
            policy_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def update_an_application_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Update an Application level throttle policy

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

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationThrottlePolicy
            OK.
            Policy updated.

        Examples
        --------
        from fern import FernApi, ThrottleLimit, ThrottleLimitType

        client = FernApi()
        client.application_policies.update_an_application_level_throttle_policy(
            policy_id_="policyId",
            policy_name="policyName",
            default_limit=ThrottleLimit(
                time_unit="timeUnit",
                type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                unit_time=1,
            ),
        )
        """
        _response = self._raw_client.update_an_application_level_throttle_policy(
            policy_id_,
            default_limit=default_limit,
            policy_name=policy_name,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    def delete_an_application_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an Application level throttle policy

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
        client.application_policies.delete_an_application_level_throttle_policy(
            policy_id="policyId",
        )
        """
        _response = self._raw_client.delete_an_application_level_throttle_policy(
            policy_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data


class AsyncApplicationPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationPoliciesClient
        """
        return self._raw_client

    async def get_all_application_level_throttle_policies(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicyList:
        """
        Get all Application level throttle policies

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
        ApplicationThrottlePolicyList
            OK.
            Policies returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_policies.get_all_application_level_throttle_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_application_level_throttle_policies(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def add_an_application_level_throttle_policy(
        self,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Add an Application level throttle policy

        Parameters
        ----------
        default_limit : ThrottleLimit

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationThrottlePolicy
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ThrottleLimit, ThrottleLimitType

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_policies.add_an_application_level_throttle_policy(
                policy_name="policyName",
                default_limit=ThrottleLimit(
                    time_unit="timeUnit",
                    type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
                    unit_time=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_an_application_level_throttle_policy(
            default_limit=default_limit,
            policy_name=policy_name,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_an_application_policy(
        self,
        policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Retrieve an Application Policy providing the policy name.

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
        ApplicationThrottlePolicy
            OK.
            Policy returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_policies.retrieve_an_application_policy(
                policy_id="policyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_an_application_policy(
            policy_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def update_an_application_level_throttle_policy(
        self,
        policy_id_: str,
        *,
        default_limit: ThrottleLimit,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationThrottlePolicy:
        """
        Update an Application level throttle policy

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

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationThrottlePolicy
            OK.
            Policy updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ThrottleLimit, ThrottleLimitType

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_policies.update_an_application_level_throttle_policy(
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
        _response = await self._raw_client.update_an_application_level_throttle_policy(
            policy_id_,
            default_limit=default_limit,
            policy_name=policy_name,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_an_application_level_throttle_policy(
        self,
        policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an Application level throttle policy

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
            await client.application_policies.delete_an_application_level_throttle_policy(
                policy_id="policyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_application_level_throttle_policy(
            policy_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data
