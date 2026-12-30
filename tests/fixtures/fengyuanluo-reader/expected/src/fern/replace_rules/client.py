

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.replace_rule import ReplaceRule
from ..types.replace_rule_list_response import ReplaceRuleListResponse
from ..types.replace_rule_test_response import ReplaceRuleTestResponse
from .raw_client import AsyncRawReplaceRulesClient, RawReplaceRulesClient
from .types.replace_rule_test_request_rule import ReplaceRuleTestRequestRule


OMIT = typing.cast(typing.Any, ...)


class ReplaceRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReplaceRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReplaceRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReplaceRulesClient
        """
        return self._raw_client

    def list_replace_rules(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReplaceRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRuleListResponse
            Replace rules.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.replace_rules.list_replace_rules()
        """
        _response = self._raw_client.list_replace_rules(request_options=request_options)
        return _response.data

    def create_replace_rule(
        self,
        *,
        id: int,
        name: str,
        pattern: str,
        replacement: str,
        scope_title: bool,
        scope_content: bool,
        is_enabled: bool,
        is_regex: bool,
        timeout_millisecond: int,
        order: int,
        group: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        exclude_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReplaceRule:
        """
        Parameters
        ----------
        id : int

        name : str

        pattern : str

        replacement : str

        scope_title : bool

        scope_content : bool

        is_enabled : bool

        is_regex : bool

        timeout_millisecond : int

        order : int

        group : typing.Optional[str]

        scope : typing.Optional[str]

        exclude_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRule
            Created replace rule.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.replace_rules.create_replace_rule(
            id=1,
            name="Plain Replace",
            group="default",
            pattern="foo",
            replacement="bar",
            scope="body",
            scope_title=False,
            scope_content=True,
            is_enabled=True,
            is_regex=False,
            timeout_millisecond=3000,
            order=0,
        )
        """
        _response = self._raw_client.create_replace_rule(
            id=id,
            name=name,
            pattern=pattern,
            replacement=replacement,
            scope_title=scope_title,
            scope_content=scope_content,
            is_enabled=is_enabled,
            is_regex=is_regex,
            timeout_millisecond=timeout_millisecond,
            order=order,
            group=group,
            scope=scope,
            exclude_scope=exclude_scope,
            request_options=request_options,
        )
        return _response.data

    def update_replace_rule(
        self,
        rule_id: int,
        *,
        id: int,
        name: str,
        pattern: str,
        replacement: str,
        scope_title: bool,
        scope_content: bool,
        is_enabled: bool,
        is_regex: bool,
        timeout_millisecond: int,
        order: int,
        group: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        exclude_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReplaceRule:
        """
        Parameters
        ----------
        rule_id : int

        id : int

        name : str

        pattern : str

        replacement : str

        scope_title : bool

        scope_content : bool

        is_enabled : bool

        is_regex : bool

        timeout_millisecond : int

        order : int

        group : typing.Optional[str]

        scope : typing.Optional[str]

        exclude_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRule
            Updated replace rule.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.replace_rules.update_replace_rule(
            rule_id=1000000,
            id=1000000,
            name="name",
            pattern="pattern",
            replacement="replacement",
            scope_title=True,
            scope_content=True,
            is_enabled=True,
            is_regex=True,
            timeout_millisecond=1000000,
            order=1,
        )
        """
        _response = self._raw_client.update_replace_rule(
            rule_id,
            id=id,
            name=name,
            pattern=pattern,
            replacement=replacement,
            scope_title=scope_title,
            scope_content=scope_content,
            is_enabled=is_enabled,
            is_regex=is_regex,
            timeout_millisecond=timeout_millisecond,
            order=order,
            group=group,
            scope=scope,
            exclude_scope=exclude_scope,
            request_options=request_options,
        )
        return _response.data

    def delete_replace_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        rule_id : int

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
        client.replace_rules.delete_replace_rule(
            rule_id=1000000,
        )
        """
        _response = self._raw_client.delete_replace_rule(rule_id, request_options=request_options)
        return _response.data

    def test_replace_rule(
        self, *, rule: ReplaceRuleTestRequestRule, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ReplaceRuleTestResponse:
        """
        Parameters
        ----------
        rule : ReplaceRuleTestRequestRule

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRuleTestResponse
            Replacement result.

        Examples
        --------
        from fern import FernApi, ReplaceRule

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.replace_rules.test_replace_rule(
            rule=ReplaceRule(
                id=1000000,
                name="name",
                pattern="pattern",
                replacement="replacement",
                scope_title=True,
                scope_content=True,
                is_enabled=True,
                is_regex=True,
                timeout_millisecond=1000000,
                order=1,
            ),
            text="text",
        )
        """
        _response = self._raw_client.test_replace_rule(rule=rule, text=text, request_options=request_options)
        return _response.data


class AsyncReplaceRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReplaceRulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReplaceRulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReplaceRulesClient
        """
        return self._raw_client

    async def list_replace_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReplaceRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRuleListResponse
            Replace rules.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.replace_rules.list_replace_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_replace_rules(request_options=request_options)
        return _response.data

    async def create_replace_rule(
        self,
        *,
        id: int,
        name: str,
        pattern: str,
        replacement: str,
        scope_title: bool,
        scope_content: bool,
        is_enabled: bool,
        is_regex: bool,
        timeout_millisecond: int,
        order: int,
        group: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        exclude_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReplaceRule:
        """
        Parameters
        ----------
        id : int

        name : str

        pattern : str

        replacement : str

        scope_title : bool

        scope_content : bool

        is_enabled : bool

        is_regex : bool

        timeout_millisecond : int

        order : int

        group : typing.Optional[str]

        scope : typing.Optional[str]

        exclude_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRule
            Created replace rule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.replace_rules.create_replace_rule(
                id=1,
                name="Plain Replace",
                group="default",
                pattern="foo",
                replacement="bar",
                scope="body",
                scope_title=False,
                scope_content=True,
                is_enabled=True,
                is_regex=False,
                timeout_millisecond=3000,
                order=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_replace_rule(
            id=id,
            name=name,
            pattern=pattern,
            replacement=replacement,
            scope_title=scope_title,
            scope_content=scope_content,
            is_enabled=is_enabled,
            is_regex=is_regex,
            timeout_millisecond=timeout_millisecond,
            order=order,
            group=group,
            scope=scope,
            exclude_scope=exclude_scope,
            request_options=request_options,
        )
        return _response.data

    async def update_replace_rule(
        self,
        rule_id: int,
        *,
        id: int,
        name: str,
        pattern: str,
        replacement: str,
        scope_title: bool,
        scope_content: bool,
        is_enabled: bool,
        is_regex: bool,
        timeout_millisecond: int,
        order: int,
        group: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        exclude_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReplaceRule:
        """
        Parameters
        ----------
        rule_id : int

        id : int

        name : str

        pattern : str

        replacement : str

        scope_title : bool

        scope_content : bool

        is_enabled : bool

        is_regex : bool

        timeout_millisecond : int

        order : int

        group : typing.Optional[str]

        scope : typing.Optional[str]

        exclude_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRule
            Updated replace rule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.replace_rules.update_replace_rule(
                rule_id=1000000,
                id=1000000,
                name="name",
                pattern="pattern",
                replacement="replacement",
                scope_title=True,
                scope_content=True,
                is_enabled=True,
                is_regex=True,
                timeout_millisecond=1000000,
                order=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_replace_rule(
            rule_id,
            id=id,
            name=name,
            pattern=pattern,
            replacement=replacement,
            scope_title=scope_title,
            scope_content=scope_content,
            is_enabled=is_enabled,
            is_regex=is_regex,
            timeout_millisecond=timeout_millisecond,
            order=order,
            group=group,
            scope=scope,
            exclude_scope=exclude_scope,
            request_options=request_options,
        )
        return _response.data

    async def delete_replace_rule(
        self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        rule_id : int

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
            await client.replace_rules.delete_replace_rule(
                rule_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_replace_rule(rule_id, request_options=request_options)
        return _response.data

    async def test_replace_rule(
        self, *, rule: ReplaceRuleTestRequestRule, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ReplaceRuleTestResponse:
        """
        Parameters
        ----------
        rule : ReplaceRuleTestRequestRule

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplaceRuleTestResponse
            Replacement result.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ReplaceRule

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.replace_rules.test_replace_rule(
                rule=ReplaceRule(
                    id=1000000,
                    name="name",
                    pattern="pattern",
                    replacement="replacement",
                    scope_title=True,
                    scope_content=True,
                    is_enabled=True,
                    is_regex=True,
                    timeout_millisecond=1000000,
                    order=1,
                ),
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.test_replace_rule(rule=rule, text=text, request_options=request_options)
        return _response.data
