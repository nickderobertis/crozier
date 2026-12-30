

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_data_feed_stats import ApiResponseDataFeedStats
from ..types.api_response_list_data_feed import ApiResponseListDataFeed
from ..types.api_response_list_data_feed_stats import ApiResponseListDataFeedStats
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_predicate_data_feed import ApiResponsePredicateDataFeed
from .raw_client import AsyncRawDataFeedApiClient, RawDataFeedApiClient


OMIT = typing.cast(typing.Any, ...)


class DataFeedApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDataFeedApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDataFeedApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDataFeedApiClient
        """
        return self._raw_client

    def create_predicate_data_feed(
        self,
        *,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.create_predicate_data_feed()
        """
        _response = self._raw_client.create_predicate_data_feed(
            uuid_=uuid_,
            name=name,
            predicate_lang=predicate_lang,
            data_source_endpoint=data_source_endpoint,
            predicate=predicate,
            auth_type=auth_type,
            tags=tags,
            archive=archive,
            sync=sync,
            filter_groups=filter_groups,
            federated=federated,
            request_options=request_options,
        )
        return _response.data

    def update_predicate_data_feed(
        self,
        *,
        update_groups: typing.Optional[bool] = None,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        update_groups : typing.Optional[bool]

        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.update_predicate_data_feed()
        """
        _response = self._raw_client.update_predicate_data_feed(
            update_groups=update_groups,
            uuid_=uuid_,
            name=name,
            predicate_lang=predicate_lang,
            data_source_endpoint=data_source_endpoint,
            predicate=predicate,
            auth_type=auth_type,
            tags=tags,
            archive=archive,
            sync=sync,
            filter_groups=filter_groups,
            federated=federated,
            request_options=request_options,
        )
        return _response.data

    def get_data_feeds(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListDataFeed:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_data_feeds()
        """
        _response = self._raw_client.get_data_feeds(request_options=request_options)
        return _response.data

    def get_existing_cot_types_for_data_feed(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_existing_cot_types_for_data_feed(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_existing_cot_types_for_data_feed(uuid_, request_options=request_options)
        return _response.data

    def get_cots_for_data_feed_by_cot_type(
        self, uuid_: str, cot_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uuid_ : str

        cot_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_cots_for_data_feed_by_cot_type(
            uuid_="uuid",
            cot_type="cot_type",
        )
        """
        _response = self._raw_client.get_cots_for_data_feed_by_cot_type(
            uuid_, cot_type, request_options=request_options
        )
        return _response.data

    def get_stats_for_data_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListDataFeedStats:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListDataFeedStats
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_stats_for_data_feed()
        """
        _response = self._raw_client.get_stats_for_data_feed(request_options=request_options)
        return _response.data

    def get_stats_for_data_feed1(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeedStats:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeedStats
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_stats_for_data_feed1(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_stats_for_data_feed1(uuid_, request_options=request_options)
        return _response.data

    def get_predicate_data_feed_by_guid(
        self, feed_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        feed_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_predicate_data_feed_by_guid(
            feed_uuid="feedUuid",
        )
        """
        _response = self._raw_client.get_predicate_data_feed_by_guid(feed_uuid, request_options=request_options)
        return _response.data

    def get_data_feeds_in_bbox(
        self, bbox: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        bbox : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_data_feeds_in_bbox(
            bbox="bbox",
        )
        """
        _response = self._raw_client.get_data_feeds_in_bbox(bbox, request_options=request_options)
        return _response.data

    def get_data_feeds_in_polygon(
        self,
        *,
        points: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        points : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.get_data_feeds_in_polygon(
            points=["points"],
        )
        """
        _response = self._raw_client.get_data_feeds_in_polygon(points=points, request_options=request_options)
        return _response.data

    def delete_predicate_data_feed(
        self, feed_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        feed_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.data_feed_api.delete_predicate_data_feed(
            feed_guid="feedGuid",
        )
        """
        _response = self._raw_client.delete_predicate_data_feed(feed_guid, request_options=request_options)
        return _response.data


class AsyncDataFeedApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDataFeedApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDataFeedApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDataFeedApiClient
        """
        return self._raw_client

    async def create_predicate_data_feed(
        self,
        *,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.create_predicate_data_feed()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_predicate_data_feed(
            uuid_=uuid_,
            name=name,
            predicate_lang=predicate_lang,
            data_source_endpoint=data_source_endpoint,
            predicate=predicate,
            auth_type=auth_type,
            tags=tags,
            archive=archive,
            sync=sync,
            filter_groups=filter_groups,
            federated=federated,
            request_options=request_options,
        )
        return _response.data

    async def update_predicate_data_feed(
        self,
        *,
        update_groups: typing.Optional[bool] = None,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        update_groups : typing.Optional[bool]

        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.update_predicate_data_feed()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_predicate_data_feed(
            update_groups=update_groups,
            uuid_=uuid_,
            name=name,
            predicate_lang=predicate_lang,
            data_source_endpoint=data_source_endpoint,
            predicate=predicate,
            auth_type=auth_type,
            tags=tags,
            archive=archive,
            sync=sync,
            filter_groups=filter_groups,
            federated=federated,
            request_options=request_options,
        )
        return _response.data

    async def get_data_feeds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListDataFeed:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_data_feeds()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_feeds(request_options=request_options)
        return _response.data

    async def get_existing_cot_types_for_data_feed(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_existing_cot_types_for_data_feed(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_existing_cot_types_for_data_feed(uuid_, request_options=request_options)
        return _response.data

    async def get_cots_for_data_feed_by_cot_type(
        self, uuid_: str, cot_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uuid_ : str

        cot_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_cots_for_data_feed_by_cot_type(
                uuid_="uuid",
                cot_type="cot_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cots_for_data_feed_by_cot_type(
            uuid_, cot_type, request_options=request_options
        )
        return _response.data

    async def get_stats_for_data_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListDataFeedStats:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListDataFeedStats
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_stats_for_data_feed()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_for_data_feed(request_options=request_options)
        return _response.data

    async def get_stats_for_data_feed1(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeedStats:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeedStats
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_stats_for_data_feed1(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats_for_data_feed1(uuid_, request_options=request_options)
        return _response.data

    async def get_predicate_data_feed_by_guid(
        self, feed_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        feed_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_predicate_data_feed_by_guid(
                feed_uuid="feedUuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_predicate_data_feed_by_guid(feed_uuid, request_options=request_options)
        return _response.data

    async def get_data_feeds_in_bbox(
        self, bbox: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        bbox : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_data_feeds_in_bbox(
                bbox="bbox",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_feeds_in_bbox(bbox, request_options=request_options)
        return _response.data

    async def get_data_feeds_in_polygon(
        self,
        *,
        points: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        points : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.get_data_feeds_in_polygon(
                points=["points"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_feeds_in_polygon(points=points, request_options=request_options)
        return _response.data

    async def delete_predicate_data_feed(
        self, feed_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponsePredicateDataFeed:
        """
        Parameters
        ----------
        feed_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePredicateDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.data_feed_api.delete_predicate_data_feed(
                feed_guid="feedGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_predicate_data_feed(feed_guid, request_options=request_options)
        return _response.data
