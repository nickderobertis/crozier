

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fixed_offset_rule import FixedOffsetRule
from ..types.grouping_rule import GroupingRule
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.paginated_rule_list import PaginatedRuleList
from ..types.r_rule import RRule
from ..types.relative_offset_rule import RelativeOffsetRule
from ..types.rule import Rule
from ..types.rule_preview_request import RulePreviewRequest
from ..types.rule_preview_response import RulePreviewResponse
from ..types.rule_request_rule_type import RuleRequestRuleType
from .raw_client import AsyncRawSchedulingRulesClient, RawSchedulingRulesClient
from .types.patched_rule_request_rule_type import PatchedRuleRequestRuleType


OMIT = typing.cast(typing.Any, ...)


class SchedulingRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchedulingRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchedulingRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchedulingRulesClient
        """
        return self._raw_client

    def get_rules(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedRuleList:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedRuleList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.get_rules()
        """
        _response = self._raw_client.get_rules(
            limit=limit, offset=offset, ordering=ordering, search=search, request_options=request_options
        )
        return _response.data

    def create_rule(
        self,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi, RuleRequestRuleType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.create_rule(
            title="title",
            rule_type=RuleRequestRuleType.RRULE,
        )
        """
        _response = self._raw_client.create_rule(
            title=title,
            rule_type=rule_type,
            id=id,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def get_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Rule:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.get_rule(
            id="id",
        )
        """
        _response = self._raw_client.get_rule(id, request_options=request_options)
        return _response.data

    def update_rule(
        self,
        id_: str,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this rule.

        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi, RuleRequestRuleType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.update_rule(
            id_="id",
            title="title",
            rule_type=RuleRequestRuleType.RRULE,
        )
        """
        _response = self._raw_client.update_rule(
            id_,
            title=title,
            rule_type=rule_type,
            id=id,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def delete_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.delete_rule(
            id="id",
        )
        """
        _response = self._raw_client.delete_rule(id, request_options=request_options)
        return _response.data

    def patch_rule(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        rule_type: typing.Optional[PatchedRuleRequestRuleType] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this rule.

        id : typing.Optional[str]

        title : typing.Optional[str]

        rule_type : typing.Optional[PatchedRuleRequestRuleType]
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.patch_rule(
            id_path_param="id",
        )
        """
        _response = self._raw_client.patch_rule(
            id_path_param,
            id=id,
            title=title,
            rule_type=rule_type,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def duplicate_rule(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.duplicate_rule(
            id="id",
        )
        """
        _response = self._raw_client.duplicate_rule(id, title=title, request_options=request_options)
        return _response.data

    def get_rule_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedChangeHistory:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedChangeHistory


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.get_rule_history_records(
            id="id",
        )
        """
        _response = self._raw_client.get_rule_history_records(id, request_options=request_options)
        return _response.data

    def get_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.get_rule_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.get_rule_history_record(id, version, request_options=request_options)
        return _response.data

    def restore_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.restore_rule_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.restore_rule_history_record(id, version, request_options=request_options)
        return _response.data

    def preview_rule(
        self, *, request: RulePreviewRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> RulePreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request : RulePreviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulePreviewResponse


        Examples
        --------
        import datetime

        from fern import FernApi, RRule, RRuleFreq, RulePreviewRequest_Rrule

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.scheduling_rules.preview_rule(
            request=RulePreviewRequest_Rrule(
                rrule=RRule(
                    freq=RRuleFreq.YEARLY,
                    datestart=datetime.date.fromisoformat(
                        "2023-01-15",
                    ),
                ),
            ),
        )
        """
        _response = self._raw_client.preview_rule(request=request, request_options=request_options)
        return _response.data


class AsyncSchedulingRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchedulingRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchedulingRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchedulingRulesClient
        """
        return self._raw_client

    async def get_rules(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedRuleList:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedRuleList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.get_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rules(
            limit=limit, offset=offset, ordering=ordering, search=search, request_options=request_options
        )
        return _response.data

    async def create_rule(
        self,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RuleRequestRuleType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.create_rule(
                title="title",
                rule_type=RuleRequestRuleType.RRULE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_rule(
            title=title,
            rule_type=rule_type,
            id=id,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def get_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Rule:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.get_rule(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rule(id, request_options=request_options)
        return _response.data

    async def update_rule(
        self,
        id_: str,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this rule.

        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RuleRequestRuleType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.update_rule(
                id_="id",
                title="title",
                rule_type=RuleRequestRuleType.RRULE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_rule(
            id_,
            title=title,
            rule_type=rule_type,
            id=id,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def delete_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.delete_rule(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_rule(id, request_options=request_options)
        return _response.data

    async def patch_rule(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        rule_type: typing.Optional[PatchedRuleRequestRuleType] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this rule.

        id : typing.Optional[str]

        title : typing.Optional[str]

        rule_type : typing.Optional[PatchedRuleRequestRuleType]
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.patch_rule(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_rule(
            id_path_param,
            id=id,
            title=title,
            rule_type=rule_type,
            rrule=rrule,
            grouping_rule=grouping_rule,
            fixed_offset_rule=fixed_offset_rule,
            relative_offset_rule=relative_offset_rule,
            business_calendar=business_calendar,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def duplicate_rule(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.duplicate_rule(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.duplicate_rule(id, title=title, request_options=request_options)
        return _response.data

    async def get_rule_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedChangeHistory:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedChangeHistory


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.get_rule_history_records(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rule_history_records(id, request_options=request_options)
        return _response.data

    async def get_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.get_rule_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rule_history_record(id, version, request_options=request_options)
        return _response.data

    async def restore_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Rule:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.restore_rule_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_rule_history_record(id, version, request_options=request_options)
        return _response.data

    async def preview_rule(
        self, *, request: RulePreviewRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> RulePreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request : RulePreviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RulePreviewResponse


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, RRule, RRuleFreq, RulePreviewRequest_Rrule

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.scheduling_rules.preview_rule(
                request=RulePreviewRequest_Rrule(
                    rrule=RRule(
                        freq=RRuleFreq.YEARLY,
                        datestart=datetime.date.fromisoformat(
                            "2023-01-15",
                        ),
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_rule(request=request, request_options=request_options)
        return _response.data
