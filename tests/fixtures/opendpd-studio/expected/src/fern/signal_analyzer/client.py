

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.analyzer_config import AnalyzerConfig
from ..types.analyzer_dataset import AnalyzerDataset
from ..types.analyzer_source import AnalyzerSource
from ..types.analyzer_source_info import AnalyzerSourceInfo
from ..types.signal_analysis import SignalAnalysis
from .raw_client import AsyncRawSignalAnalyzerClient, RawSignalAnalyzerClient


OMIT = typing.cast(typing.Any, ...)


class SignalAnalyzerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSignalAnalyzerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSignalAnalyzerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSignalAnalyzerClient
        """
        return self._raw_client

    def analyze(
        self,
        *,
        source: AnalyzerSource,
        config: typing.Optional[AnalyzerConfig] = OMIT,
        reference: typing.Optional[AnalyzerSource] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalAnalysis:
        """
        Parameters
        ----------
        source : AnalyzerSource

        config : typing.Optional[AnalyzerConfig]

        reference : typing.Optional[AnalyzerSource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalAnalysis
            Successful Response

        Examples
        --------
        from fern import AnalyzerSource, AnalyzerSourceKind, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_analyzer.analyze(
            source=AnalyzerSource(
                kind=AnalyzerSourceKind.GENERATED,
                source_id="source_id",
            ),
        )
        """
        _response = self._raw_client.analyze(
            source=source, config=config, reference=reference, request_options=request_options
        )
        return _response.data

    def datasets(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[AnalyzerDataset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AnalyzerDataset]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_analyzer.datasets()
        """
        _response = self._raw_client.datasets(request_options=request_options)
        return _response.data

    def sources(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[AnalyzerSourceInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AnalyzerSourceInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_analyzer.sources()
        """
        _response = self._raw_client.sources(request_options=request_options)
        return _response.data

    def upload(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> AnalyzerSourceInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerSourceInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_analyzer.upload()
        """
        _response = self._raw_client.upload(file=file, request_options=request_options)
        return _response.data


class AsyncSignalAnalyzerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSignalAnalyzerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSignalAnalyzerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSignalAnalyzerClient
        """
        return self._raw_client

    async def analyze(
        self,
        *,
        source: AnalyzerSource,
        config: typing.Optional[AnalyzerConfig] = OMIT,
        reference: typing.Optional[AnalyzerSource] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignalAnalysis:
        """
        Parameters
        ----------
        source : AnalyzerSource

        config : typing.Optional[AnalyzerConfig]

        reference : typing.Optional[AnalyzerSource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalAnalysis
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AnalyzerSource, AnalyzerSourceKind, AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_analyzer.analyze(
                source=AnalyzerSource(
                    kind=AnalyzerSourceKind.GENERATED,
                    source_id="source_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze(
            source=source, config=config, reference=reference, request_options=request_options
        )
        return _response.data

    async def datasets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AnalyzerDataset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AnalyzerDataset]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_analyzer.datasets()


        asyncio.run(main())
        """
        _response = await self._raw_client.datasets(request_options=request_options)
        return _response.data

    async def sources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AnalyzerSourceInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AnalyzerSourceInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_analyzer.sources()


        asyncio.run(main())
        """
        _response = await self._raw_client.sources(request_options=request_options)
        return _response.data

    async def upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AnalyzerSourceInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalyzerSourceInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_analyzer.upload()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload(file=file, request_options=request_options)
        return _response.data
