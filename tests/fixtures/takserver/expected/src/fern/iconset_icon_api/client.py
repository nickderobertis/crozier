

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_set_string import ApiResponseSetString
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawIconsetIconApiClient, RawIconsetIconApiClient


OMIT = typing.cast(typing.Any, ...)


class IconsetIconApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIconsetIconApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIconsetIconApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIconsetIconApiClient
        """
        return self._raw_client

    def post_iconset_zip(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.iconset_icon_api.post_iconset_zip(
            file="file",
        )
        """
        _response = self._raw_client.post_iconset_zip(file=file, request_options=request_options)
        return _response.data

    def get_icon_url(
        self,
        *,
        iconsetpath: typing.Optional[str] = None,
        cot_type: typing.Optional[str] = None,
        medevac: typing.Optional[bool] = None,
        group_name: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        color: typing.Optional[int] = None,
        relative: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        iconsetpath : typing.Optional[str]

        cot_type : typing.Optional[str]

        medevac : typing.Optional[bool]

        group_name : typing.Optional[str]

        role : typing.Optional[str]

        color : typing.Optional[int]

        relative : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.iconset_icon_api.get_icon_url()
        """
        _response = self._raw_client.get_icon_url(
            iconsetpath=iconsetpath,
            cot_type=cot_type,
            medevac=medevac,
            group_name=group_name,
            role=role,
            color=color,
            relative=relative,
            request_options=request_options,
        )
        return _response.data

    def get_all_icon_urls_for_iconset(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uid : str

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
        client.iconset_icon_api.get_all_icon_urls_for_iconset(
            uid="uid",
        )
        """
        _response = self._raw_client.get_all_icon_urls_for_iconset(uid, request_options=request_options)
        return _response.data

    def get_all_iconset_uids(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseSetString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.iconset_icon_api.get_all_iconset_uids()
        """
        _response = self._raw_client.get_all_iconset_uids(request_options=request_options)
        return _response.data

    def get_icon_image(
        self,
        *,
        iconsetpath: typing.Optional[str] = None,
        cot_type: typing.Optional[str] = None,
        medevac: typing.Optional[bool] = None,
        group_name: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        color: typing.Optional[int] = None,
        relative: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        iconsetpath : typing.Optional[str]

        cot_type : typing.Optional[str]

        medevac : typing.Optional[bool]

        group_name : typing.Optional[str]

        role : typing.Optional[str]

        color : typing.Optional[int]

        relative : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.iconset_icon_api.get_icon_image()
        """
        _response = self._raw_client.get_icon_image(
            iconsetpath=iconsetpath,
            cot_type=cot_type,
            medevac=medevac,
            group_name=group_name,
            role=role,
            color=color,
            relative=relative,
            request_options=request_options,
        )
        return _response.data

    def get_icon(
        self, uid: str, group: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        group : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.iconset_icon_api.get_icon(
            uid="uid",
            group="group",
            name="name",
        )
        """
        _response = self._raw_client.get_icon(uid, group, name, request_options=request_options)
        return _response.data


class AsyncIconsetIconApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIconsetIconApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIconsetIconApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIconsetIconApiClient
        """
        return self._raw_client

    async def post_iconset_zip(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.iconset_icon_api.post_iconset_zip(
                file="file",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_iconset_zip(file=file, request_options=request_options)
        return _response.data

    async def get_icon_url(
        self,
        *,
        iconsetpath: typing.Optional[str] = None,
        cot_type: typing.Optional[str] = None,
        medevac: typing.Optional[bool] = None,
        group_name: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        color: typing.Optional[int] = None,
        relative: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        iconsetpath : typing.Optional[str]

        cot_type : typing.Optional[str]

        medevac : typing.Optional[bool]

        group_name : typing.Optional[str]

        role : typing.Optional[str]

        color : typing.Optional[int]

        relative : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.iconset_icon_api.get_icon_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_icon_url(
            iconsetpath=iconsetpath,
            cot_type=cot_type,
            medevac=medevac,
            group_name=group_name,
            role=role,
            color=color,
            relative=relative,
            request_options=request_options,
        )
        return _response.data

    async def get_all_icon_urls_for_iconset(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        uid : str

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
            await client.iconset_icon_api.get_all_icon_urls_for_iconset(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_icon_urls_for_iconset(uid, request_options=request_options)
        return _response.data

    async def get_all_iconset_uids(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.iconset_icon_api.get_all_iconset_uids()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_iconset_uids(request_options=request_options)
        return _response.data

    async def get_icon_image(
        self,
        *,
        iconsetpath: typing.Optional[str] = None,
        cot_type: typing.Optional[str] = None,
        medevac: typing.Optional[bool] = None,
        group_name: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        color: typing.Optional[int] = None,
        relative: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        iconsetpath : typing.Optional[str]

        cot_type : typing.Optional[str]

        medevac : typing.Optional[bool]

        group_name : typing.Optional[str]

        role : typing.Optional[str]

        color : typing.Optional[int]

        relative : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.iconset_icon_api.get_icon_image()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_icon_image(
            iconsetpath=iconsetpath,
            cot_type=cot_type,
            medevac=medevac,
            group_name=group_name,
            role=role,
            color=color,
            relative=relative,
            request_options=request_options,
        )
        return _response.data

    async def get_icon(
        self, uid: str, group: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        group : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.iconset_icon_api.get_icon(
                uid="uid",
                group="group",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_icon(uid, group, name, request_options=request_options)
        return _response.data
