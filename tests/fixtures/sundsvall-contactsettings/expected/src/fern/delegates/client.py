

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.delegate import Delegate
from ..types.filter import Filter
from ..types.find_delegates_parameters import FindDelegatesParameters
from ..types.rule import Rule
from .raw_client import AsyncRawDelegatesClient, RawDelegatesClient


OMIT = typing.cast(typing.Any, ...)


class DelegatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDelegatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDelegatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDelegatesClient
        """
        return self._raw_client

    def find_by_parameters(
        self,
        municipality_id: str,
        *,
        query_parameters: FindDelegatesParameters,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Delegate]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        query_parameters : FindDelegatesParameters

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Delegate]
            Successful operation

        Examples
        --------
        from fern import FernApi, FindDelegatesParameters

        client = FernApi()
        client.delegates.find_by_parameters(
            municipality_id="municipalityId",
            query_parameters=FindDelegatesParameters(),
        )
        """
        _response = self._raw_client.find_by_parameters(
            municipality_id, query_parameters=query_parameters, request_options=request_options
        )
        return _response.data

    def create1(
        self,
        municipality_id: str,
        *,
        principal_id: str,
        agent_id: str,
        filters: typing.Sequence[Filter],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        principal_id : str
            Contact setting ID of the delegate principal (owner)

        agent_id : str
            Contact setting ID of the delegate agent

        filters : typing.Sequence[Filter]
            Filters used by this delegate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Filter, Operator, Rule

        client = FernApi()
        client.delegates.create1(
            municipality_id="municipalityId",
            principal_id="0d64c132-3aea-11ec-8d3d-0242ac130003",
            agent_id="4a758ca4-6df5-43f4-a7ce-612f51f9da09",
            filters=[
                Filter(
                    rules=[
                        Rule(
                            attribute_name="facilityId",
                            operator=Operator.EQUALS,
                            attribute_value="12345678",
                        )
                    ],
                )
            ],
        )
        """
        _response = self._raw_client.create1(
            municipality_id,
            principal_id=principal_id,
            agent_id=agent_id,
            filters=filters,
            request_options=request_options,
        )
        return _response.data

    def create2(
        self,
        municipality_id: str,
        id_: str,
        *,
        rules: typing.Sequence[Rule],
        id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        channel: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            Delegate ID

        rules : typing.Sequence[Rule]
            The filter rules.
            If more than one rule exists, there will be an implicit AND-condition between the rules.
            I.e. all rules must evaluate to true in order to pass the filter.

        id : typing.Optional[str]
            ID of the filter

        alias : typing.Optional[str]
            The filter alias

        channel : typing.Optional[str]
            The channel that created this filter.

        created : typing.Optional[dt.datetime]
            Timestamp when filter was created

        modified : typing.Optional[dt.datetime]
            Timestamp when filter was last modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Operator, Rule

        client = FernApi()
        client.delegates.create2(
            municipality_id="municipalityId",
            id_="81471222-5798-11e9-ae24-57fa13b361e1",
            rules=[
                Rule(
                    attribute_name="facilityId",
                    operator=Operator.EQUALS,
                    attribute_value="12345678",
                )
            ],
        )
        """
        _response = self._raw_client.create2(
            municipality_id,
            id_,
            rules=rules,
            id=id,
            alias=alias,
            channel=channel,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def read1(
        self, municipality_id: str, id: str, filter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Filter:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        filter_id : str
            Delegate filter ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Filter
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delegates.read1(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
            filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
        )
        """
        _response = self._raw_client.read1(municipality_id, id, filter_id, request_options=request_options)
        return _response.data

    def delete1(
        self, municipality_id: str, id: str, filter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        filter_id : str
            Delegate filter ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delegates.delete1(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
            filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
        )
        """
        _response = self._raw_client.delete1(municipality_id, id, filter_id, request_options=request_options)
        return _response.data

    def update1(
        self,
        municipality_id: str,
        id_: str,
        filter_id: str,
        *,
        rules: typing.Sequence[Rule],
        id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        channel: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Filter:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            Delegate ID

        filter_id : str
            Delegate filter ID

        rules : typing.Sequence[Rule]
            The filter rules.
            If more than one rule exists, there will be an implicit AND-condition between the rules.
            I.e. all rules must evaluate to true in order to pass the filter.

        id : typing.Optional[str]
            ID of the filter

        alias : typing.Optional[str]
            The filter alias

        channel : typing.Optional[str]
            The channel that created this filter.

        created : typing.Optional[dt.datetime]
            Timestamp when filter was created

        modified : typing.Optional[dt.datetime]
            Timestamp when filter was last modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Filter
            Successful operation

        Examples
        --------
        from fern import FernApi, Operator, Rule

        client = FernApi()
        client.delegates.update1(
            municipality_id="municipalityId",
            id_="81471222-5798-11e9-ae24-57fa13b361e1",
            filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
            rules=[
                Rule(
                    attribute_name="facilityId",
                    operator=Operator.EQUALS,
                    attribute_value="12345678",
                )
            ],
        )
        """
        _response = self._raw_client.update1(
            municipality_id,
            id_,
            filter_id,
            rules=rules,
            id=id,
            alias=alias,
            channel=channel,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def read2(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Delegate:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Delegate
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delegates.read2(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.read2(municipality_id, id, request_options=request_options)
        return _response.data

    def delete2(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delegates.delete2(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.delete2(municipality_id, id, request_options=request_options)
        return _response.data


class AsyncDelegatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDelegatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDelegatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDelegatesClient
        """
        return self._raw_client

    async def find_by_parameters(
        self,
        municipality_id: str,
        *,
        query_parameters: FindDelegatesParameters,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Delegate]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        query_parameters : FindDelegatesParameters

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Delegate]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FindDelegatesParameters

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.find_by_parameters(
                municipality_id="municipalityId",
                query_parameters=FindDelegatesParameters(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_by_parameters(
            municipality_id, query_parameters=query_parameters, request_options=request_options
        )
        return _response.data

    async def create1(
        self,
        municipality_id: str,
        *,
        principal_id: str,
        agent_id: str,
        filters: typing.Sequence[Filter],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        principal_id : str
            Contact setting ID of the delegate principal (owner)

        agent_id : str
            Contact setting ID of the delegate agent

        filters : typing.Sequence[Filter]
            Filters used by this delegate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Filter, Operator, Rule

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.create1(
                municipality_id="municipalityId",
                principal_id="0d64c132-3aea-11ec-8d3d-0242ac130003",
                agent_id="4a758ca4-6df5-43f4-a7ce-612f51f9da09",
                filters=[
                    Filter(
                        rules=[
                            Rule(
                                attribute_name="facilityId",
                                operator=Operator.EQUALS,
                                attribute_value="12345678",
                            )
                        ],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create1(
            municipality_id,
            principal_id=principal_id,
            agent_id=agent_id,
            filters=filters,
            request_options=request_options,
        )
        return _response.data

    async def create2(
        self,
        municipality_id: str,
        id_: str,
        *,
        rules: typing.Sequence[Rule],
        id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        channel: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            Delegate ID

        rules : typing.Sequence[Rule]
            The filter rules.
            If more than one rule exists, there will be an implicit AND-condition between the rules.
            I.e. all rules must evaluate to true in order to pass the filter.

        id : typing.Optional[str]
            ID of the filter

        alias : typing.Optional[str]
            The filter alias

        channel : typing.Optional[str]
            The channel that created this filter.

        created : typing.Optional[dt.datetime]
            Timestamp when filter was created

        modified : typing.Optional[dt.datetime]
            Timestamp when filter was last modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Operator, Rule

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.create2(
                municipality_id="municipalityId",
                id_="81471222-5798-11e9-ae24-57fa13b361e1",
                rules=[
                    Rule(
                        attribute_name="facilityId",
                        operator=Operator.EQUALS,
                        attribute_value="12345678",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create2(
            municipality_id,
            id_,
            rules=rules,
            id=id,
            alias=alias,
            channel=channel,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def read1(
        self, municipality_id: str, id: str, filter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Filter:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        filter_id : str
            Delegate filter ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Filter
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.read1(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
                filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read1(municipality_id, id, filter_id, request_options=request_options)
        return _response.data

    async def delete1(
        self, municipality_id: str, id: str, filter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        filter_id : str
            Delegate filter ID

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
            await client.delegates.delete1(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
                filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete1(municipality_id, id, filter_id, request_options=request_options)
        return _response.data

    async def update1(
        self,
        municipality_id: str,
        id_: str,
        filter_id: str,
        *,
        rules: typing.Sequence[Rule],
        id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        channel: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Filter:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id_ : str
            Delegate ID

        filter_id : str
            Delegate filter ID

        rules : typing.Sequence[Rule]
            The filter rules.
            If more than one rule exists, there will be an implicit AND-condition between the rules.
            I.e. all rules must evaluate to true in order to pass the filter.

        id : typing.Optional[str]
            ID of the filter

        alias : typing.Optional[str]
            The filter alias

        channel : typing.Optional[str]
            The channel that created this filter.

        created : typing.Optional[dt.datetime]
            Timestamp when filter was created

        modified : typing.Optional[dt.datetime]
            Timestamp when filter was last modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Filter
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Operator, Rule

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.update1(
                municipality_id="municipalityId",
                id_="81471222-5798-11e9-ae24-57fa13b361e1",
                filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
                rules=[
                    Rule(
                        attribute_name="facilityId",
                        operator=Operator.EQUALS,
                        attribute_value="12345678",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update1(
            municipality_id,
            id_,
            filter_id,
            rules=rules,
            id=id,
            alias=alias,
            channel=channel,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def read2(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Delegate:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Delegate
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delegates.read2(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read2(municipality_id, id, request_options=request_options)
        return _response.data

    async def delete2(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Delegate ID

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
            await client.delegates.delete2(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete2(municipality_id, id, request_options=request_options)
        return _response.data
