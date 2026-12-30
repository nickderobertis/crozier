

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.commercial_segment_schema import CommercialSegmentSchema
from ..types.id_schema import IdSchema
from .raw_client import AsyncRawCommercialSegmentClient, RawCommercialSegmentClient


OMIT = typing.cast(typing.Any, ...)


class CommercialSegmentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCommercialSegmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCommercialSegmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCommercialSegmentClient
        """
        return self._raw_client

    def get_all_commercial_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CommercialSegmentSchema]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CommercialSegmentSchema]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.commercial_segment.get_all_commercial_segments()
        """
        _response = self._raw_client.get_all_commercial_segments(request_options=request_options)
        return _response.data

    def create_commercial_segment_id(
        self,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
        client.commercial_segment.create_commercial_segment_id()
        """
        _response = self._raw_client.create_commercial_segment_id(
            id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def create_commercial_segment(
        self,
        id_: IdSchema,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : IdSchema

        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
        client.commercial_segment.create_commercial_segment(
            id_="id",
        )
        """
        _response = self._raw_client.create_commercial_segment(
            id_, id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_commercial_segment(
        self, id: IdSchema, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : IdSchema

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
        client.commercial_segment.delete_commercial_segment(
            id="id",
        )
        """
        _response = self._raw_client.delete_commercial_segment(id, request_options=request_options)
        return _response.data

    def update_commercial_segment(
        self,
        id_: IdSchema,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : IdSchema

        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
        client.commercial_segment.update_commercial_segment(
            id_="id",
        )
        """
        _response = self._raw_client.update_commercial_segment(
            id_, id=id, name=name, description=description, request_options=request_options
        )
        return _response.data


class AsyncCommercialSegmentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCommercialSegmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCommercialSegmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCommercialSegmentClient
        """
        return self._raw_client

    async def get_all_commercial_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CommercialSegmentSchema]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CommercialSegmentSchema]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.commercial_segment.get_all_commercial_segments()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_commercial_segments(request_options=request_options)
        return _response.data

    async def create_commercial_segment_id(
        self,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
            await client.commercial_segment.create_commercial_segment_id()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_commercial_segment_id(
            id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def create_commercial_segment(
        self,
        id_: IdSchema,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : IdSchema

        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
            await client.commercial_segment.create_commercial_segment(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_commercial_segment(
            id_, id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_commercial_segment(
        self, id: IdSchema, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : IdSchema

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
            await client.commercial_segment.delete_commercial_segment(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_commercial_segment(id, request_options=request_options)
        return _response.data

    async def update_commercial_segment(
        self,
        id_: IdSchema,
        *,
        id: typing.Optional[IdSchema] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : IdSchema

        id : typing.Optional[IdSchema]

        name : typing.Optional[str]

        description : typing.Optional[str]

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
            await client.commercial_segment.update_commercial_segment(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_commercial_segment(
            id_, id=id, name=name, description=description, request_options=request_options
        )
        return _response.data
