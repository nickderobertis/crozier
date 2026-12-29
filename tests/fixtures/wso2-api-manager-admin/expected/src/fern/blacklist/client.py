

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.blocking_condition import BlockingCondition
from ..types.blocking_condition_list import BlockingConditionList
from .raw_client import AsyncRawBlacklistClient, RawBlacklistClient


OMIT = typing.cast(typing.Any, ...)


class BlacklistClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBlacklistClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBlacklistClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBlacklistClient
        """
        return self._raw_client

    def get_all_blocking_condtions(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingConditionList:
        """
        Get all blocking condtions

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
        BlockingConditionList
            OK.
            Blocking conditions returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.blacklist.get_all_blocking_condtions()
        """
        _response = self._raw_client.get_all_blocking_condtions(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    def add_a_blocking_condition(
        self,
        *,
        condition_type: str,
        condition_value: str,
        condition_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingCondition:
        """
        Add a Blocking condition

        Parameters
        ----------
        condition_type : str

        condition_value : str

        condition_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlockingCondition
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.blacklist.add_a_blocking_condition(
            condition_type="conditionType",
            condition_value="conditionValue",
        )
        """
        _response = self._raw_client.add_a_blocking_condition(
            condition_type=condition_type,
            condition_value=condition_value,
            condition_id=condition_id,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_blocking_condition(
        self,
        condition_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingCondition:
        """
        Retrieve a Blocking Condition providing the condition Id

        Parameters
        ----------
        condition_id : str
            Blocking condition identifier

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
        BlockingCondition
            OK.
            Condition returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.blacklist.retrieve_a_blocking_condition(
            condition_id="conditionId",
        )
        """
        _response = self._raw_client.retrieve_a_blocking_condition(
            condition_id,
            if_none_match=if_none_match,
            if_modified_since=if_modified_since,
            request_options=request_options,
        )
        return _response.data

    def delete_a_blocking_condition(
        self,
        condition_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a Blocking condition

        Parameters
        ----------
        condition_id : str
            Blocking condition identifier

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
        client.blacklist.delete_a_blocking_condition(
            condition_id="conditionId",
        )
        """
        _response = self._raw_client.delete_a_blocking_condition(
            condition_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data


class AsyncBlacklistClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBlacklistClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBlacklistClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBlacklistClient
        """
        return self._raw_client

    async def get_all_blocking_condtions(
        self,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingConditionList:
        """
        Get all blocking condtions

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
        BlockingConditionList
            OK.
            Blocking conditions returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.blacklist.get_all_blocking_condtions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_blocking_condtions(
            if_none_match=if_none_match, if_modified_since=if_modified_since, request_options=request_options
        )
        return _response.data

    async def add_a_blocking_condition(
        self,
        *,
        condition_type: str,
        condition_value: str,
        condition_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingCondition:
        """
        Add a Blocking condition

        Parameters
        ----------
        condition_type : str

        condition_value : str

        condition_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlockingCondition
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.blacklist.add_a_blocking_condition(
                condition_type="conditionType",
                condition_value="conditionValue",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_a_blocking_condition(
            condition_type=condition_type,
            condition_value=condition_value,
            condition_id=condition_id,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_blocking_condition(
        self,
        condition_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlockingCondition:
        """
        Retrieve a Blocking Condition providing the condition Id

        Parameters
        ----------
        condition_id : str
            Blocking condition identifier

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
        BlockingCondition
            OK.
            Condition returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.blacklist.retrieve_a_blocking_condition(
                condition_id="conditionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_blocking_condition(
            condition_id,
            if_none_match=if_none_match,
            if_modified_since=if_modified_since,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_blocking_condition(
        self,
        condition_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a Blocking condition

        Parameters
        ----------
        condition_id : str
            Blocking condition identifier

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
            await client.blacklist.delete_a_blocking_condition(
                condition_id="conditionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_blocking_condition(
            condition_id, if_match=if_match, if_unmodified_since=if_unmodified_since, request_options=request_options
        )
        return _response.data
