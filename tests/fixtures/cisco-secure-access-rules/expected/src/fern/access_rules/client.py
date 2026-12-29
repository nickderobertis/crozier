

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.regions import Regions
from ..types.rule import Rule
from ..types.rule_action import RuleAction
from ..types.rule_conditions_inner import RuleConditionsInner
from ..types.rule_filters import RuleFilters
from ..types.rule_id import RuleId
from ..types.rule_settings_inner import RuleSettingsInner
from ..types.rules import Rules
from ..types.rules_response import RulesResponse
from .raw_client import AsyncRawAccessRulesClient, RawAccessRulesClient
from .types.put_rules_request_properties_item import PutRulesRequestPropertiesItem


OMIT = typing.cast(typing.Any, ...)


class AccessRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAccessRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAccessRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAccessRulesClient
        """
        return self._raw_client

    def list_rules(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        rule_name: typing.Optional[str] = None,
        filters: typing.Optional[RuleFilters] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rules:
        """
        List the rules in the policy for the organization.

        Parameters
        ----------
        offset : typing.Optional[int]
            The place to start reading in the collection. The default value is `0`.
            For example, the offset of the first page in the collection is `0`.
            If the limit is 10, the offset for next page is `10`.

        limit : typing.Optional[int]
            Set the number of items on a page. The maximum items that are allowed on a page in the response are 1000.

        rule_name : typing.Optional[str]
            Filter the rules using the name of the rule or a sequence of characters found in the rule name.

        filters : typing.Optional[RuleFilters]
            Filter the rules by one or more properties.
            Filter on: `ruleName`, `ruleDescription`, `ruleIsEnabled`, `ruleIsDefault`, `ruleAction`, `attributeName` and `attributeValue`, `settingName` and `settingValue`,
            `rulePriority`, `destinations`, `sources`, `ruleConditions`.
            Specify the properties in the JSON format.
            **Note:** Filter on either `ruleConditions` or the `sources` and `destinations` properties, but not both sets of properties.

            Example:

            ```
            {
              "destinations": [
                "umbrella.destination.destination_list_ids": "*"
              ],
              "sources": [
                "umbrella.source.identity_ids": "*"
              ],
              "rulePriority": "1,2,3"
            }
            ```

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rules
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.list_rules(
            rule_name="Allow all rule",
        )
        """
        _response = self._raw_client.list_rules(
            offset=offset, limit=limit, rule_name=rule_name, filters=filters, request_options=request_options
        )
        return _response.data

    def add_rule(
        self,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_priority: typing.Optional[int] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        Create a rule on the policy for the organization.

        Parameters
        ----------
        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_priority : typing.Optional[int]
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        from fern import (
            AttributeNameDestination,
            AttributeNameSource,
            AttributeOperator,
            FernApi,
            RuleAction,
            RuleConditionsInner,
            RuleSettingsInner,
            SettingName,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.add_rule(
            rule_name="Test rule",
            rule_description="The description for the rule.",
            rule_action=RuleAction.ALLOW,
            rule_conditions=[
                RuleConditionsInner(
                    attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
                    attribute_value=True,
                    attribute_operator=AttributeOperator.EQUAL_TO,
                ),
                RuleConditionsInner(
                    attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
                    attribute_value=True,
                    attribute_operator=AttributeOperator.EQUAL_TO,
                ),
            ],
            rule_settings=[
                RuleSettingsInner(
                    setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
                    setting_value="PUBLIC_INTERNET",
                )
            ],
        )
        """
        _response = self._raw_client.add_rule(
            rule_name=rule_name,
            rule_action=rule_action,
            rule_conditions=rule_conditions,
            rule_settings=rule_settings,
            rule_description=rule_description,
            rule_priority=rule_priority,
            rule_is_enabled=rule_is_enabled,
            request_options=request_options,
        )
        return _response.data

    def put_rules(
        self,
        *,
        rule_ids: typing.Sequence[RuleId],
        properties: typing.Sequence[PutRulesRequestPropertiesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RulesResponse:
        """
        Enable or disable the rules on the policy.

        Parameters
        ----------
        rule_ids : typing.Sequence[RuleId]
            The list of rule IDs for the rules. Set the `rulesIsEnabled` property on these rules.

        properties : typing.Sequence[PutRulesRequestPropertiesItem]
            The list of the `ruleIsEnabled` setting for the rules.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesResponse
            OK

        Examples
        --------
        from fern.access_rules import PutRulesRequestPropertiesItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.put_rules(
            rule_ids=[591713, 591710],
            properties=[
                PutRulesRequestPropertiesItem(
                    rule_is_enabled=True,
                ),
                PutRulesRequestPropertiesItem(
                    rule_is_enabled=False,
                ),
            ],
        )
        """
        _response = self._raw_client.put_rules(
            rule_ids=rule_ids, properties=properties, request_options=request_options
        )
        return _response.data

    def get_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Rule:
        """
        Get the details about the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.get_rule(
            rule_id=1,
        )
        """
        _response = self._raw_client.get_rule(rule_id, request_options=request_options)
        return _response.data

    def put_rule(
        self,
        rule_id: int,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_priority: int,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        Update the properties on the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_priority : int
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        from fern import (
            AttributeNameDestination,
            AttributeNameSource,
            AttributeOperator,
            FernApi,
            RuleAction,
            RuleConditionsInner,
            RuleSettingsInner,
            SettingName,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.put_rule(
            rule_id=1,
            rule_name="Test rule",
            rule_description="The description for the rule.",
            rule_action=RuleAction.ALLOW,
            rule_priority=25,
            rule_conditions=[
                RuleConditionsInner(
                    attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
                    attribute_value=True,
                    attribute_operator=AttributeOperator.EQUAL_TO,
                ),
                RuleConditionsInner(
                    attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
                    attribute_value=True,
                    attribute_operator=AttributeOperator.EQUAL_TO,
                ),
            ],
            rule_settings=[
                RuleSettingsInner(
                    setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
                    setting_value="PUBLIC_INTERNET",
                )
            ],
        )
        """
        _response = self._raw_client.put_rule(
            rule_id,
            rule_name=rule_name,
            rule_action=rule_action,
            rule_priority=rule_priority,
            rule_conditions=rule_conditions,
            rule_settings=rule_settings,
            rule_description=rule_description,
            rule_is_enabled=rule_is_enabled,
            request_options=request_options,
        )
        return _response.data

    def delete_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a rule on the policy for the organization.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.delete_rule(
            rule_id=1,
        )
        """
        _response = self._raw_client.delete_rule(rule_id, request_options=request_options)
        return _response.data

    def get_regional_locations(self, *, request_options: typing.Optional[RequestOptions] = None) -> Regions:
        """
        List the regional information for the continents and countries.
        You can use the country code to create a block on the traffic defined in an internet access rule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Regions
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access_rules.get_regional_locations()
        """
        _response = self._raw_client.get_regional_locations(request_options=request_options)
        return _response.data


class AsyncAccessRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAccessRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAccessRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAccessRulesClient
        """
        return self._raw_client

    async def list_rules(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        rule_name: typing.Optional[str] = None,
        filters: typing.Optional[RuleFilters] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rules:
        """
        List the rules in the policy for the organization.

        Parameters
        ----------
        offset : typing.Optional[int]
            The place to start reading in the collection. The default value is `0`.
            For example, the offset of the first page in the collection is `0`.
            If the limit is 10, the offset for next page is `10`.

        limit : typing.Optional[int]
            Set the number of items on a page. The maximum items that are allowed on a page in the response are 1000.

        rule_name : typing.Optional[str]
            Filter the rules using the name of the rule or a sequence of characters found in the rule name.

        filters : typing.Optional[RuleFilters]
            Filter the rules by one or more properties.
            Filter on: `ruleName`, `ruleDescription`, `ruleIsEnabled`, `ruleIsDefault`, `ruleAction`, `attributeName` and `attributeValue`, `settingName` and `settingValue`,
            `rulePriority`, `destinations`, `sources`, `ruleConditions`.
            Specify the properties in the JSON format.
            **Note:** Filter on either `ruleConditions` or the `sources` and `destinations` properties, but not both sets of properties.

            Example:

            ```
            {
              "destinations": [
                "umbrella.destination.destination_list_ids": "*"
              ],
              "sources": [
                "umbrella.source.identity_ids": "*"
              ],
              "rulePriority": "1,2,3"
            }
            ```

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rules
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.list_rules(
                rule_name="Allow all rule",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_rules(
            offset=offset, limit=limit, rule_name=rule_name, filters=filters, request_options=request_options
        )
        return _response.data

    async def add_rule(
        self,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_priority: typing.Optional[int] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        Create a rule on the policy for the organization.

        Parameters
        ----------
        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_priority : typing.Optional[int]
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AttributeNameDestination,
            AttributeNameSource,
            AttributeOperator,
            RuleAction,
            RuleConditionsInner,
            RuleSettingsInner,
            SettingName,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.add_rule(
                rule_name="Test rule",
                rule_description="The description for the rule.",
                rule_action=RuleAction.ALLOW,
                rule_conditions=[
                    RuleConditionsInner(
                        attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
                        attribute_value=True,
                        attribute_operator=AttributeOperator.EQUAL_TO,
                    ),
                    RuleConditionsInner(
                        attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
                        attribute_value=True,
                        attribute_operator=AttributeOperator.EQUAL_TO,
                    ),
                ],
                rule_settings=[
                    RuleSettingsInner(
                        setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
                        setting_value="PUBLIC_INTERNET",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_rule(
            rule_name=rule_name,
            rule_action=rule_action,
            rule_conditions=rule_conditions,
            rule_settings=rule_settings,
            rule_description=rule_description,
            rule_priority=rule_priority,
            rule_is_enabled=rule_is_enabled,
            request_options=request_options,
        )
        return _response.data

    async def put_rules(
        self,
        *,
        rule_ids: typing.Sequence[RuleId],
        properties: typing.Sequence[PutRulesRequestPropertiesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RulesResponse:
        """
        Enable or disable the rules on the policy.

        Parameters
        ----------
        rule_ids : typing.Sequence[RuleId]
            The list of rule IDs for the rules. Set the `rulesIsEnabled` property on these rules.

        properties : typing.Sequence[PutRulesRequestPropertiesItem]
            The list of the `ruleIsEnabled` setting for the rules.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulesResponse
            OK

        Examples
        --------
        import asyncio

        from fern.access_rules import PutRulesRequestPropertiesItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.put_rules(
                rule_ids=[591713, 591710],
                properties=[
                    PutRulesRequestPropertiesItem(
                        rule_is_enabled=True,
                    ),
                    PutRulesRequestPropertiesItem(
                        rule_is_enabled=False,
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_rules(
            rule_ids=rule_ids, properties=properties, request_options=request_options
        )
        return _response.data

    async def get_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Rule:
        """
        Get the details about the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.get_rule(
                rule_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rule(rule_id, request_options=request_options)
        return _response.data

    async def put_rule(
        self,
        rule_id: int,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_priority: int,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        Update the properties on the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_priority : int
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AttributeNameDestination,
            AttributeNameSource,
            AttributeOperator,
            RuleAction,
            RuleConditionsInner,
            RuleSettingsInner,
            SettingName,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.put_rule(
                rule_id=1,
                rule_name="Test rule",
                rule_description="The description for the rule.",
                rule_action=RuleAction.ALLOW,
                rule_priority=25,
                rule_conditions=[
                    RuleConditionsInner(
                        attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
                        attribute_value=True,
                        attribute_operator=AttributeOperator.EQUAL_TO,
                    ),
                    RuleConditionsInner(
                        attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
                        attribute_value=True,
                        attribute_operator=AttributeOperator.EQUAL_TO,
                    ),
                ],
                rule_settings=[
                    RuleSettingsInner(
                        setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
                        setting_value="PUBLIC_INTERNET",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_rule(
            rule_id,
            rule_name=rule_name,
            rule_action=rule_action,
            rule_priority=rule_priority,
            rule_conditions=rule_conditions,
            rule_settings=rule_settings,
            rule_description=rule_description,
            rule_is_enabled=rule_is_enabled,
            request_options=request_options,
        )
        return _response.data

    async def delete_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a rule on the policy for the organization.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.delete_rule(
                rule_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_rule(rule_id, request_options=request_options)
        return _response.data

    async def get_regional_locations(self, *, request_options: typing.Optional[RequestOptions] = None) -> Regions:
        """
        List the regional information for the continents and countries.
        You can use the country code to create a block on the traffic defined in an internet access rule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Regions
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access_rules.get_regional_locations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_locations(request_options=request_options)
        return _response.data
