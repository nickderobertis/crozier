

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.figure_panel import FigurePanel
from ..types.figure_preview import FigurePreview
from ..types.figure_sources import FigureSources
from ..types.figure_spec_mode import FigureSpecMode
from ..types.figure_spec_version import FigureSpecVersion
from ..types.figure_spec_width import FigureSpecWidth
from .raw_client import AsyncRawPublicationFiguresClient, RawPublicationFiguresClient


OMIT = typing.cast(typing.Any, ...)


class PublicationFiguresClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPublicationFiguresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPublicationFiguresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPublicationFiguresClient
        """
        return self._raw_client

    def preview(
        self,
        *,
        panels: typing.Sequence[FigurePanel],
        profiles: typing.Dict[str, typing.Any],
        reference_run_id: str,
        title: str,
        mode: typing.Optional[FigureSpecMode] = OMIT,
        version: typing.Optional[FigureSpecVersion] = OMIT,
        width: typing.Optional[FigureSpecWidth] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FigurePreview:
        """
        Parameters
        ----------
        panels : typing.Sequence[FigurePanel]

        profiles : typing.Dict[str, typing.Any]

        reference_run_id : str

        title : str

        mode : typing.Optional[FigureSpecMode]

        version : typing.Optional[FigureSpecVersion]

        width : typing.Optional[FigureSpecWidth]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FigurePreview
            Successful Response

        Examples
        --------
        from fern import FernApi, FigurePanel, FigureTrace

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.publication_figures.preview(
            panels=[
                FigurePanel(
                    traces=[
                        FigureTrace(
                            run_id="run_id",
                            trace_name="trace_name",
                        )
                    ],
                )
            ],
            profiles={"key": "value"},
            reference_run_id="reference_run_id",
            title="title",
        )
        """
        _response = self._raw_client.preview(
            panels=panels,
            profiles=profiles,
            reference_run_id=reference_run_id,
            title=title,
            mode=mode,
            version=version,
            width=width,
            request_options=request_options,
        )
        return _response.data

    def sources(
        self, *, profiles: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> FigureSources:
        """
        Parameters
        ----------
        profiles : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FigureSources
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.publication_figures.sources(
            profiles={"key": "value"},
        )
        """
        _response = self._raw_client.sources(profiles=profiles, request_options=request_options)
        return _response.data

    def reproduction(self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.publication_figures.reproduction(
            figure_id="figure_id",
        )
        """
        _response = self._raw_client.reproduction(figure_id, request_options=request_options)
        return _response.data


class AsyncPublicationFiguresClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPublicationFiguresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPublicationFiguresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPublicationFiguresClient
        """
        return self._raw_client

    async def preview(
        self,
        *,
        panels: typing.Sequence[FigurePanel],
        profiles: typing.Dict[str, typing.Any],
        reference_run_id: str,
        title: str,
        mode: typing.Optional[FigureSpecMode] = OMIT,
        version: typing.Optional[FigureSpecVersion] = OMIT,
        width: typing.Optional[FigureSpecWidth] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FigurePreview:
        """
        Parameters
        ----------
        panels : typing.Sequence[FigurePanel]

        profiles : typing.Dict[str, typing.Any]

        reference_run_id : str

        title : str

        mode : typing.Optional[FigureSpecMode]

        version : typing.Optional[FigureSpecVersion]

        width : typing.Optional[FigureSpecWidth]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FigurePreview
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FigurePanel, FigureTrace

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publication_figures.preview(
                panels=[
                    FigurePanel(
                        traces=[
                            FigureTrace(
                                run_id="run_id",
                                trace_name="trace_name",
                            )
                        ],
                    )
                ],
                profiles={"key": "value"},
                reference_run_id="reference_run_id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview(
            panels=panels,
            profiles=profiles,
            reference_run_id=reference_run_id,
            title=title,
            mode=mode,
            version=version,
            width=width,
            request_options=request_options,
        )
        return _response.data

    async def sources(
        self, *, profiles: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> FigureSources:
        """
        Parameters
        ----------
        profiles : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FigureSources
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publication_figures.sources(
                profiles={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sources(profiles=profiles, request_options=request_options)
        return _response.data

    async def reproduction(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publication_figures.reproduction(
                figure_id="figure_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reproduction(figure_id, request_options=request_options)
        return _response.data
