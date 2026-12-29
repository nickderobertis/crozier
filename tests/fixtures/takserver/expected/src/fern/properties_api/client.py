

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_collection_string import ApiResponseCollectionString
from ..types.api_response_entry_string_string import ApiResponseEntryStringString
from ..types.api_response_map_string_collection_string import ApiResponseMapStringCollectionString
from .raw_client import AsyncRawPropertiesApiClient, RawPropertiesApiClient


OMIT = typing.cast(typing.Any, ...)


class PropertiesApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPropertiesApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPropertiesApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPropertiesApiClient
        """
        return self._raw_client

    def store_property(
        self,
        uid: str,
        *,
        value: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseEntryStringString:
        """
        Parameters
        ----------
        uid : str

        value : typing.Optional[str]

        key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryStringString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.store_property(
            uid="uid",
        )
        """
        _response = self._raw_client.store_property(uid, value=value, key=key, request_options=request_options)
        return _response.data

    def get_property_for_uid(
        self, uid: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionString:
        """
        Parameters
        ----------
        uid : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.get_property_for_uid(
            uid="uid",
            key="key",
        )
        """
        _response = self._raw_client.get_property_for_uid(uid, key, request_options=request_options)
        return _response.data

    def clear_property(self, uid: str, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.clear_property(
            uid="uid",
            key="key",
        )
        """
        _response = self._raw_client.clear_property(uid, key, request_options=request_options)
        return _response.data

    def get_all_property_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringCollectionString:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringCollectionString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.get_all_property_for_uid(
            uid="uid",
        )
        """
        _response = self._raw_client.get_all_property_for_uid(uid, request_options=request_options)
        return _response.data

    def clear_all_property(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.clear_all_property(
            uid="uid",
        )
        """
        _response = self._raw_client.clear_all_property(uid, request_options=request_options)
        return _response.data

    def get_all_property_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.properties_api.get_all_property_keys()
        """
        _response = self._raw_client.get_all_property_keys(request_options=request_options)
        return _response.data


class AsyncPropertiesApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPropertiesApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPropertiesApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPropertiesApiClient
        """
        return self._raw_client

    async def store_property(
        self,
        uid: str,
        *,
        value: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseEntryStringString:
        """
        Parameters
        ----------
        uid : str

        value : typing.Optional[str]

        key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseEntryStringString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.properties_api.store_property(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.store_property(uid, value=value, key=key, request_options=request_options)
        return _response.data

    async def get_property_for_uid(
        self, uid: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionString:
        """
        Parameters
        ----------
        uid : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.properties_api.get_property_for_uid(
                uid="uid",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_property_for_uid(uid, key, request_options=request_options)
        return _response.data

    async def clear_property(
        self, uid: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uid : str

        key : str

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
            await client.properties_api.clear_property(
                uid="uid",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_property(uid, key, request_options=request_options)
        return _response.data

    async def get_all_property_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringCollectionString:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringCollectionString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.properties_api.get_all_property_for_uid(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_property_for_uid(uid, request_options=request_options)
        return _response.data

    async def clear_all_property(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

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
            await client.properties_api.clear_all_property(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_all_property(uid, request_options=request_options)
        return _response.data

    async def get_all_property_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.properties_api.get_all_property_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_property_keys(request_options=request_options)
        return _response.data
