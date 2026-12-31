

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_read_only import IdReadOnly
from ..types.label import Label
from ..types.location_rule import LocationRule
from ..types.location_rule_parameters import LocationRuleParameters
from ..types.location_rule_type import LocationRuleType
from ..types.location_rule_update_conditions import LocationRuleUpdateConditions
from ..types.response_default_resource import ResponseDefaultResource
from ..types.rule_enabled import RuleEnabled
from ..types.time_created import TimeCreated
from ..types.time_updated import TimeUpdated
from .raw_client import AsyncRawLocationrulesClient, RawLocationrulesClient
from .types.get_location_rules_response import GetLocationRulesResponse


OMIT = typing.cast(typing.Any, ...)


class LocationrulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLocationrulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLocationrulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLocationrulesClient
        """
        return self._raw_client

    def get_location_rules(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        type: typing.Optional[LocationRuleType] = None,
        enabled: typing.Optional[RuleEnabled] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetLocationRulesResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        type : typing.Optional[LocationRuleType]
            Filter based on the type of location rule.

        enabled : typing.Optional[RuleEnabled]
            Filter based on the `enabled` property.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLocationRulesResponse
            A JSON object containing a list of location rules

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.locationrules.get_location_rules(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
            label="Foo Bar",
            enabled=True,
        )
        """
        _response = self._raw_client.get_location_rules(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            type=type,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    def add_location_rule(
        self,
        *,
        conditions: typing.Optional[LocationRuleUpdateConditions] = OMIT,
        enabled: typing.Optional[RuleEnabled] = OMIT,
        label: typing.Optional[Label] = OMIT,
        parameters: typing.Optional[LocationRuleParameters] = OMIT,
        type: typing.Optional[LocationRuleType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        conditions : typing.Optional[LocationRuleUpdateConditions]
            Scope of this rule, e.g. moves at or away from a specific location or towards a specific location. The `from_location` is mandatory. The `to_location` is either mandatory, optional or not allowed depending on rule type.

        enabled : typing.Optional[RuleEnabled]

        label : typing.Optional[Label]

        parameters : typing.Optional[LocationRuleParameters]

        type : typing.Optional[LocationRuleType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.locationrules.add_location_rule()
        """
        _response = self._raw_client.add_location_rule(
            conditions=conditions,
            enabled=enabled,
            label=label,
            parameters=parameters,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def get_location_rule_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LocationRule:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocationRule
            A JSON object containing the location rule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.locationrules.get_location_rule_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_location_rule_by_id(id, request_options=request_options)
        return _response.data

    def update_location_rule(
        self,
        id: str,
        *,
        conditions: typing.Optional[LocationRuleUpdateConditions] = OMIT,
        enabled: typing.Optional[RuleEnabled] = OMIT,
        label: typing.Optional[Label] = OMIT,
        parameters: typing.Optional[LocationRuleParameters] = OMIT,
        type: typing.Optional[LocationRuleType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        conditions : typing.Optional[LocationRuleUpdateConditions]
            Scope of this rule, e.g. moves at or away from a specific location or towards a specific location. The `from_location` is mandatory. The `to_location` is either mandatory, optional or not allowed depending on rule type.

        enabled : typing.Optional[RuleEnabled]

        label : typing.Optional[Label]

        parameters : typing.Optional[LocationRuleParameters]

        type : typing.Optional[LocationRuleType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.locationrules.update_location_rule(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_location_rule(
            id,
            conditions=conditions,
            enabled=enabled,
            label=label,
            parameters=parameters,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def delete_location_rule(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.locationrules.delete_location_rule(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_location_rule(id, request_options=request_options)
        return _response.data


class AsyncLocationrulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLocationrulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLocationrulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLocationrulesClient
        """
        return self._raw_client

    async def get_location_rules(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        type: typing.Optional[LocationRuleType] = None,
        enabled: typing.Optional[RuleEnabled] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetLocationRulesResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        type : typing.Optional[LocationRuleType]
            Filter based on the type of location rule.

        enabled : typing.Optional[RuleEnabled]
            Filter based on the `enabled` property.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLocationRulesResponse
            A JSON object containing a list of location rules

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.locationrules.get_location_rules(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
                label="Foo Bar",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_location_rules(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            type=type,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    async def add_location_rule(
        self,
        *,
        conditions: typing.Optional[LocationRuleUpdateConditions] = OMIT,
        enabled: typing.Optional[RuleEnabled] = OMIT,
        label: typing.Optional[Label] = OMIT,
        parameters: typing.Optional[LocationRuleParameters] = OMIT,
        type: typing.Optional[LocationRuleType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        conditions : typing.Optional[LocationRuleUpdateConditions]
            Scope of this rule, e.g. moves at or away from a specific location or towards a specific location. The `from_location` is mandatory. The `to_location` is either mandatory, optional or not allowed depending on rule type.

        enabled : typing.Optional[RuleEnabled]

        label : typing.Optional[Label]

        parameters : typing.Optional[LocationRuleParameters]

        type : typing.Optional[LocationRuleType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.locationrules.add_location_rule()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_location_rule(
            conditions=conditions,
            enabled=enabled,
            label=label,
            parameters=parameters,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def get_location_rule_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LocationRule:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocationRule
            A JSON object containing the location rule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.locationrules.get_location_rule_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_location_rule_by_id(id, request_options=request_options)
        return _response.data

    async def update_location_rule(
        self,
        id: str,
        *,
        conditions: typing.Optional[LocationRuleUpdateConditions] = OMIT,
        enabled: typing.Optional[RuleEnabled] = OMIT,
        label: typing.Optional[Label] = OMIT,
        parameters: typing.Optional[LocationRuleParameters] = OMIT,
        type: typing.Optional[LocationRuleType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        conditions : typing.Optional[LocationRuleUpdateConditions]
            Scope of this rule, e.g. moves at or away from a specific location or towards a specific location. The `from_location` is mandatory. The `to_location` is either mandatory, optional or not allowed depending on rule type.

        enabled : typing.Optional[RuleEnabled]

        label : typing.Optional[Label]

        parameters : typing.Optional[LocationRuleParameters]

        type : typing.Optional[LocationRuleType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.locationrules.update_location_rule(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_location_rule(
            id,
            conditions=conditions,
            enabled=enabled,
            label=label,
            parameters=parameters,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def delete_location_rule(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.locationrules.delete_location_rule(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_location_rule(id, request_options=request_options)
        return _response.data
