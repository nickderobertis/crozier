

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWorkDirsClient, RawWorkDirsClient


class WorkDirsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkDirsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkDirsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkDirsClient
        """
        return self._raw_client

    def get_work_dirs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Get a list of available work directories from metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.work_dirs.get_work_dirs()
        """
        _response = self._raw_client.get_work_dirs(request_options=request_options)
        return _response.data

    def get_startup_dir(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Get the directory where pythinker web was started.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.work_dirs.get_startup_dir()
        """
        _response = self._raw_client.get_startup_dir(request_options=request_options)
        return _response.data


class AsyncWorkDirsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkDirsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkDirsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkDirsClient
        """
        return self._raw_client

    async def get_work_dirs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Get a list of available work directories from metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.work_dirs.get_work_dirs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_work_dirs(request_options=request_options)
        return _response.data

    async def get_startup_dir(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Get the directory where pythinker web was started.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.work_dirs.get_startup_dir()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_startup_dir(request_options=request_options)
        return _response.data
