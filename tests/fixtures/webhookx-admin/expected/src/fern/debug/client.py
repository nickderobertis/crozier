

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDebugClient, RawDebugClient
from .types.get_debug_pprof_profile_request_profile import GetDebugPprofProfileRequestProfile


class DebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDebugClient
        """
        return self._raw_client

    def responds_the_pprof_html_page_listing_the_available_profiles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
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
        client.debug.responds_the_pprof_html_page_listing_the_available_profiles()
        """
        _response = self._raw_client.responds_the_pprof_html_page_listing_the_available_profiles(
            request_options=request_options
        )
        return _response.data

    def responds_a_specific_pprof_profile(
        self, profile: GetDebugPprofProfileRequestProfile, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        profile : GetDebugPprofProfileRequestProfile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.debug import GetDebugPprofProfileRequestProfile

        from fern import FernApi

        client = FernApi()
        client.debug.responds_a_specific_pprof_profile(
            profile=GetDebugPprofProfileRequestProfile.ALLOCS,
        )
        """
        _response = self._raw_client.responds_a_specific_pprof_profile(profile, request_options=request_options)
        return _response.data


class AsyncDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDebugClient
        """
        return self._raw_client

    async def responds_the_pprof_html_page_listing_the_available_profiles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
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
            await client.debug.responds_the_pprof_html_page_listing_the_available_profiles()


        asyncio.run(main())
        """
        _response = await self._raw_client.responds_the_pprof_html_page_listing_the_available_profiles(
            request_options=request_options
        )
        return _response.data

    async def responds_a_specific_pprof_profile(
        self, profile: GetDebugPprofProfileRequestProfile, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        profile : GetDebugPprofProfileRequestProfile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.debug import GetDebugPprofProfileRequestProfile

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.debug.responds_a_specific_pprof_profile(
                profile=GetDebugPprofProfileRequestProfile.ALLOCS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.responds_a_specific_pprof_profile(profile, request_options=request_options)
        return _response.data
