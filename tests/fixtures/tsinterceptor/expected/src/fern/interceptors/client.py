

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.interceptor_hook import InterceptorHook
from ..types.interceptor_mode import InterceptorMode
from ..types.interceptor_type import InterceptorType
from .raw_client import AsyncRawInterceptorsClient, RawInterceptorsClient
from .types.get_interceptors_interceptor_id_response import GetInterceptorsInterceptorIdResponse
from .types.get_interceptors_response import GetInterceptorsResponse
from .types.post_interceptors_response import PostInterceptorsResponse
from .types.put_interceptors_interceptor_id_response import PutInterceptorsInterceptorIdResponse


OMIT = typing.cast(typing.Any, ...)


class InterceptorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInterceptorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInterceptorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInterceptorsClient
        """
        return self._raw_client

    def list_interceptors(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsResponse:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsResponse
            Interceptor list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interceptors.list_interceptors()
        """
        _response = self._raw_client.list_interceptors(enabled=enabled, request_options=request_options)
        return _response.data

    def create_interceptor(
        self,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostInterceptorsResponse:
        """
        Parameters
        ----------
        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostInterceptorsResponse
            Created interceptor

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interceptors.create_interceptor()
        """
        _response = self._raw_client.create_interceptor(
            interceptor_id=interceptor_id,
            name=name,
            version=version,
            description=description,
            type=type,
            hooks=hooks,
            mode=mode,
            fail_open=fail_open,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def get_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interceptors.get_interceptor(
            interceptor_id=1,
        )
        """
        _response = self._raw_client.get_interceptor(interceptor_id, request_options=request_options)
        return _response.data

    def update_interceptor(
        self,
        interceptor_id_: int,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutInterceptorsInterceptorIdResponse:
        """
        Parameters
        ----------
        interceptor_id_ : int

        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutInterceptorsInterceptorIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.interceptors.update_interceptor(
            interceptor_id_=1,
        )
        """
        _response = self._raw_client.update_interceptor(
            interceptor_id_,
            interceptor_id=interceptor_id,
            name=name,
            version=version,
            description=description,
            type=type,
            hooks=hooks,
            mode=mode,
            fail_open=fail_open,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        interceptor_id : int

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
        client.interceptors.delete_interceptor(
            interceptor_id=1,
        )
        """
        _response = self._raw_client.delete_interceptor(interceptor_id, request_options=request_options)
        return _response.data


class AsyncInterceptorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInterceptorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInterceptorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInterceptorsClient
        """
        return self._raw_client

    async def list_interceptors(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsResponse:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsResponse
            Interceptor list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interceptors.list_interceptors()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_interceptors(enabled=enabled, request_options=request_options)
        return _response.data

    async def create_interceptor(
        self,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostInterceptorsResponse:
        """
        Parameters
        ----------
        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostInterceptorsResponse
            Created interceptor

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interceptors.create_interceptor()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_interceptor(
            interceptor_id=interceptor_id,
            name=name,
            version=version,
            description=description,
            type=type,
            hooks=hooks,
            mode=mode,
            fail_open=fail_open,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def get_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interceptors.get_interceptor(
                interceptor_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interceptor(interceptor_id, request_options=request_options)
        return _response.data

    async def update_interceptor(
        self,
        interceptor_id_: int,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutInterceptorsInterceptorIdResponse:
        """
        Parameters
        ----------
        interceptor_id_ : int

        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutInterceptorsInterceptorIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.interceptors.update_interceptor(
                interceptor_id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interceptor(
            interceptor_id_,
            interceptor_id=interceptor_id,
            name=name,
            version=version,
            description=description,
            type=type,
            hooks=hooks,
            mode=mode,
            fail_open=fail_open,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        interceptor_id : int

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
            await client.interceptors.delete_interceptor(
                interceptor_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_interceptor(interceptor_id, request_options=request_options)
        return _response.data
