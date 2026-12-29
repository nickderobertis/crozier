

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_rule import CustomRule
from ..types.custom_rule_list import CustomRuleList
from .raw_client import AsyncRawCustomRulesClient, RawCustomRulesClient


OMIT = typing.cast(typing.Any, ...)


class CustomRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCustomRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCustomRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCustomRulesClient
        """
        return self._raw_client

    def get_all_custom_rules(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRuleList:
        """
        Get all Custom Rules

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
        CustomRuleList
            OK.
            Policies returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.custom_rules.get_all_custom_rules()
        """
        _response = self._raw_client.get_all_custom_rules(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def add_a_custom_rule(
        self,
        *,
        key_template: str,
        siddhi_query: str,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Add a Custom Rule

        Parameters
        ----------
        key_template : str

        siddhi_query : str

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomRule
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.custom_rules.add_a_custom_rule(
            policy_name="policyName",
            key_template="keyTemplate",
            siddhi_query="siddhiQuery",
        )
        """
        _response = self._raw_client.add_a_custom_rule(
            key_template=key_template,
            siddhi_query=siddhi_query,
            policy_name=policy_name,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_custom_rule(
        self,
        rule_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Retrieve a Custom Rule providing the policy name.

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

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
        CustomRule
            OK.
            Policy returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.custom_rules.retrieve_a_custom_rule(
            rule_id="ruleId",
        )
        """
        _response = self._raw_client.retrieve_a_custom_rule(
            rule_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def update_a_custom_rule(
        self,
        rule_id: str,
        *,
        key_template: str,
        siddhi_query: str,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Update a Custom Rule

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

        key_template : str

        siddhi_query : str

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
        CustomRule
            OK.
            Policy updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.custom_rules.update_a_custom_rule(
            rule_id="ruleId",
            policy_name="policyName",
            key_template="keyTemplate",
            siddhi_query="siddhiQuery",
        )
        """
        _response = self._raw_client.update_a_custom_rule(
            rule_id,
            key_template=key_template,
            siddhi_query=siddhi_query,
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

    def delete_a_custom_rule(
        self,
        rule_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a Custom Rule

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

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
        client.custom_rules.delete_a_custom_rule(
            rule_id="ruleId",
        )
        """
        _response = self._raw_client.delete_a_custom_rule(
            rule_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data


class AsyncCustomRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCustomRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCustomRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCustomRulesClient
        """
        return self._raw_client

    async def get_all_custom_rules(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRuleList:
        """
        Get all Custom Rules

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
        CustomRuleList
            OK.
            Policies returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.custom_rules.get_all_custom_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_custom_rules(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def add_a_custom_rule(
        self,
        *,
        key_template: str,
        siddhi_query: str,
        policy_name: str,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Add a Custom Rule

        Parameters
        ----------
        key_template : str

        siddhi_query : str

        policy_name : str

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        is_deployed : typing.Optional[bool]

        policy_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomRule
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.custom_rules.add_a_custom_rule(
                policy_name="policyName",
                key_template="keyTemplate",
                siddhi_query="siddhiQuery",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_a_custom_rule(
            key_template=key_template,
            siddhi_query=siddhi_query,
            policy_name=policy_name,
            description=description,
            display_name=display_name,
            is_deployed=is_deployed,
            policy_id=policy_id,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_custom_rule(
        self,
        rule_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Retrieve a Custom Rule providing the policy name.

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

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
        CustomRule
            OK.
            Policy returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.custom_rules.retrieve_a_custom_rule(
                rule_id="ruleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_custom_rule(
            rule_id, if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def update_a_custom_rule(
        self,
        rule_id: str,
        *,
        key_template: str,
        siddhi_query: str,
        policy_name: str,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_deployed: typing.Optional[bool] = OMIT,
        policy_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomRule:
        """
        Update a Custom Rule

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

        key_template : str

        siddhi_query : str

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
        CustomRule
            OK.
            Policy updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.custom_rules.update_a_custom_rule(
                rule_id="ruleId",
                policy_name="policyName",
                key_template="keyTemplate",
                siddhi_query="siddhiQuery",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_custom_rule(
            rule_id,
            key_template=key_template,
            siddhi_query=siddhi_query,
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

    async def delete_a_custom_rule(
        self,
        rule_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a Custom Rule

        Parameters
        ----------
        rule_id : str
            Custom rule UUID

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
            await client.custom_rules.delete_a_custom_rule(
                rule_id="ruleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_custom_rule(
            rule_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data
