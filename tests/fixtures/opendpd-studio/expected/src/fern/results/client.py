

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.comparison_report import ComparisonReport
from ..types.evaluation_result import EvaluationResult
from ..types.figure_panel import FigurePanel
from ..types.figure_spec_mode import FigureSpecMode
from ..types.figure_spec_version import FigureSpecVersion
from ..types.figure_spec_width import FigureSpecWidth
from ..types.review_context import ReviewContext
from ..types.rf_conditions import RfConditions
from ..types.rf_conditions_source import RfConditionsSource
from ..types.rf_conditions_version import RfConditionsVersion
from ..types.saved_figure import SavedFigure
from .raw_client import AsyncRawResultsClient, RawResultsClient
from .types.results_compare_api_v1results_compare_get_request_format import (
    ResultsCompareApiV1ResultsCompareGetRequestFormat,
)
from .types.results_compare_api_v1results_compare_get_request_mode import (
    ResultsCompareApiV1ResultsCompareGetRequestMode,
)
from .types.results_report_api_v1results_run_id_report_get_request_format import (
    ResultsReportApiV1ResultsRunIdReportGetRequestFormat,
)
from .types.results_report_api_v1results_run_id_report_get_request_language import (
    ResultsReportApiV1ResultsRunIdReportGetRequestLanguage,
)


OMIT = typing.cast(typing.Any, ...)


class ResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResultsClient
        """
        return self._raw_client

    def figures_list(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SavedFigure]:
        """
        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SavedFigure]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.figures_list()
        """
        _response = self._raw_client.figures_list(runs=runs, request_options=request_options)
        return _response.data

    def figures_create(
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
    ) -> SavedFigure:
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
        SavedFigure
            Successful Response

        Examples
        --------
        from fern import FernApi, FigurePanel, FigureTrace

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.figures_create(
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
        _response = self._raw_client.figures_create(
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

    def figures_get(self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SavedFigure:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedFigure
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.figures_get(
            figure_id="figure_id",
        )
        """
        _response = self._raw_client.figures_get(figure_id, request_options=request_options)
        return _response.data

    def figures_export(self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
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
        client.results.figures_export(
            figure_id="figure_id",
        )
        """
        _response = self._raw_client.figures_export(figure_id, request_options=request_options)
        return _response.data

    def results_compare(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        profile: typing.Optional[str] = None,
        reference: typing.Optional[str] = None,
        mode: typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestMode] = None,
        profiles: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        format: typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonReport:
        """
        Stored results side by side with the protocol differences that forbid ranking. `format=csv` returns the
        same numbers with their provenance rows; nothing is recomputed.

        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        profile : typing.Optional[str]

        reference : typing.Optional[str]

        mode : typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestMode]

        profiles : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        format : typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.results_compare(
            runs=["runs"],
        )
        """
        _response = self._raw_client.results_compare(
            runs=runs,
            profile=profile,
            reference=reference,
            mode=mode,
            profiles=profiles,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def results_get(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationResult:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.results_get(
            run_id="run_id",
        )
        """
        _response = self._raw_client.results_get(run_id, profile=profile, request_options=request_options)
        return _response.data

    def results_profiles(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Metric profiles under which this run has a stored result (primary first).

        Parameters
        ----------
        run_id : str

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
        client.results.results_profiles(
            run_id="run_id",
        )
        """
        _response = self._raw_client.results_profiles(run_id, request_options=request_options)
        return _response.data

    def results_report(
        self,
        run_id: str,
        *,
        format: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat] = None,
        language: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        A report bound to the stored result and plot data (nothing recomputed), for download.

        Parameters
        ----------
        run_id : str

        format : typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat]

        language : typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage]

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
        client.results.results_report(
            run_id="run_id",
        )
        """
        _response = self._raw_client.results_report(
            run_id, format=format, language=language, request_options=request_options
        )
        return _response.data

    def result_review(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReviewContext:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReviewContext
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.result_review(
            run_id="run_id",
        )
        """
        _response = self._raw_client.result_review(run_id, profile=profile, request_options=request_options)
        return _response.data

    def result_conditions(
        self,
        run_id: str,
        *,
        note: str,
        average_output_power_dbm: typing.Optional[float] = OMIT,
        backoff_reference: typing.Optional[str] = OMIT,
        bias: typing.Optional[str] = OMIT,
        calibration_id: typing.Optional[str] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        dc_rails_w: typing.Optional[typing.Dict[str, float]] = OMIT,
        deembedding: typing.Optional[str] = OMIT,
        dut: typing.Optional[str] = OMIT,
        fixture: typing.Optional[str] = OMIT,
        included_rails: typing.Optional[typing.Sequence[str]] = OMIT,
        input_power_dbm: typing.Optional[float] = OMIT,
        load: typing.Optional[str] = OMIT,
        mode: typing.Optional[str] = OMIT,
        pa_dc_power_w: typing.Optional[float] = OMIT,
        power_reference_plane: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        reflection_phase_deg: typing.Optional[float] = OMIT,
        source: typing.Optional[RfConditionsSource] = OMIT,
        supply_v: typing.Optional[float] = OMIT,
        temperature_c: typing.Optional[float] = OMIT,
        version: typing.Optional[RfConditionsVersion] = OMIT,
        vswr: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RfConditions:
        """
        Parameters
        ----------
        run_id : str

        note : str

        average_output_power_dbm : typing.Optional[float]

        backoff_reference : typing.Optional[str]

        bias : typing.Optional[str]

        calibration_id : typing.Optional[str]

        carrier_frequency_hz : typing.Optional[float]

        dc_rails_w : typing.Optional[typing.Dict[str, float]]

        deembedding : typing.Optional[str]

        dut : typing.Optional[str]

        fixture : typing.Optional[str]

        included_rails : typing.Optional[typing.Sequence[str]]

        input_power_dbm : typing.Optional[float]

        load : typing.Optional[str]

        mode : typing.Optional[str]

        pa_dc_power_w : typing.Optional[float]

        power_reference_plane : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]

        reflection_phase_deg : typing.Optional[float]

        source : typing.Optional[RfConditionsSource]

        supply_v : typing.Optional[float]

        temperature_c : typing.Optional[float]

        version : typing.Optional[RfConditionsVersion]

        vswr : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RfConditions
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.results.result_conditions(
            run_id="run_id",
            note="note",
        )
        """
        _response = self._raw_client.result_conditions(
            run_id,
            note=note,
            average_output_power_dbm=average_output_power_dbm,
            backoff_reference=backoff_reference,
            bias=bias,
            calibration_id=calibration_id,
            carrier_frequency_hz=carrier_frequency_hz,
            dc_rails_w=dc_rails_w,
            deembedding=deembedding,
            dut=dut,
            fixture=fixture,
            included_rails=included_rails,
            input_power_dbm=input_power_dbm,
            load=load,
            mode=mode,
            pa_dc_power_w=pa_dc_power_w,
            power_reference_plane=power_reference_plane,
            recorded_at=recorded_at,
            reflection_phase_deg=reflection_phase_deg,
            source=source,
            supply_v=supply_v,
            temperature_c=temperature_c,
            version=version,
            vswr=vswr,
            request_options=request_options,
        )
        return _response.data


class AsyncResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResultsClient
        """
        return self._raw_client

    async def figures_list(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SavedFigure]:
        """
        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SavedFigure]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.figures_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.figures_list(runs=runs, request_options=request_options)
        return _response.data

    async def figures_create(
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
    ) -> SavedFigure:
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
        SavedFigure
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FigurePanel, FigureTrace

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.figures_create(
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
        _response = await self._raw_client.figures_create(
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

    async def figures_get(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedFigure:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedFigure
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.figures_get(
                figure_id="figure_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.figures_get(figure_id, request_options=request_options)
        return _response.data

    async def figures_export(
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
            await client.results.figures_export(
                figure_id="figure_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.figures_export(figure_id, request_options=request_options)
        return _response.data

    async def results_compare(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        profile: typing.Optional[str] = None,
        reference: typing.Optional[str] = None,
        mode: typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestMode] = None,
        profiles: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        format: typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonReport:
        """
        Stored results side by side with the protocol differences that forbid ranking. `format=csv` returns the
        same numbers with their provenance rows; nothing is recomputed.

        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        profile : typing.Optional[str]

        reference : typing.Optional[str]

        mode : typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestMode]

        profiles : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        format : typing.Optional[ResultsCompareApiV1ResultsCompareGetRequestFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.results_compare(
                runs=["runs"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.results_compare(
            runs=runs,
            profile=profile,
            reference=reference,
            mode=mode,
            profiles=profiles,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def results_get(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationResult:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.results_get(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.results_get(run_id, profile=profile, request_options=request_options)
        return _response.data

    async def results_profiles(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Metric profiles under which this run has a stored result (primary first).

        Parameters
        ----------
        run_id : str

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
            await client.results.results_profiles(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.results_profiles(run_id, request_options=request_options)
        return _response.data

    async def results_report(
        self,
        run_id: str,
        *,
        format: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat] = None,
        language: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        A report bound to the stored result and plot data (nothing recomputed), for download.

        Parameters
        ----------
        run_id : str

        format : typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat]

        language : typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage]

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
            await client.results.results_report(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.results_report(
            run_id, format=format, language=language, request_options=request_options
        )
        return _response.data

    async def result_review(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReviewContext:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReviewContext
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.result_review(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.result_review(run_id, profile=profile, request_options=request_options)
        return _response.data

    async def result_conditions(
        self,
        run_id: str,
        *,
        note: str,
        average_output_power_dbm: typing.Optional[float] = OMIT,
        backoff_reference: typing.Optional[str] = OMIT,
        bias: typing.Optional[str] = OMIT,
        calibration_id: typing.Optional[str] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        dc_rails_w: typing.Optional[typing.Dict[str, float]] = OMIT,
        deembedding: typing.Optional[str] = OMIT,
        dut: typing.Optional[str] = OMIT,
        fixture: typing.Optional[str] = OMIT,
        included_rails: typing.Optional[typing.Sequence[str]] = OMIT,
        input_power_dbm: typing.Optional[float] = OMIT,
        load: typing.Optional[str] = OMIT,
        mode: typing.Optional[str] = OMIT,
        pa_dc_power_w: typing.Optional[float] = OMIT,
        power_reference_plane: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        reflection_phase_deg: typing.Optional[float] = OMIT,
        source: typing.Optional[RfConditionsSource] = OMIT,
        supply_v: typing.Optional[float] = OMIT,
        temperature_c: typing.Optional[float] = OMIT,
        version: typing.Optional[RfConditionsVersion] = OMIT,
        vswr: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RfConditions:
        """
        Parameters
        ----------
        run_id : str

        note : str

        average_output_power_dbm : typing.Optional[float]

        backoff_reference : typing.Optional[str]

        bias : typing.Optional[str]

        calibration_id : typing.Optional[str]

        carrier_frequency_hz : typing.Optional[float]

        dc_rails_w : typing.Optional[typing.Dict[str, float]]

        deembedding : typing.Optional[str]

        dut : typing.Optional[str]

        fixture : typing.Optional[str]

        included_rails : typing.Optional[typing.Sequence[str]]

        input_power_dbm : typing.Optional[float]

        load : typing.Optional[str]

        mode : typing.Optional[str]

        pa_dc_power_w : typing.Optional[float]

        power_reference_plane : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]

        reflection_phase_deg : typing.Optional[float]

        source : typing.Optional[RfConditionsSource]

        supply_v : typing.Optional[float]

        temperature_c : typing.Optional[float]

        version : typing.Optional[RfConditionsVersion]

        vswr : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RfConditions
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.results.result_conditions(
                run_id="run_id",
                note="note",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.result_conditions(
            run_id,
            note=note,
            average_output_power_dbm=average_output_power_dbm,
            backoff_reference=backoff_reference,
            bias=bias,
            calibration_id=calibration_id,
            carrier_frequency_hz=carrier_frequency_hz,
            dc_rails_w=dc_rails_w,
            deembedding=deembedding,
            dut=dut,
            fixture=fixture,
            included_rails=included_rails,
            input_power_dbm=input_power_dbm,
            load=load,
            mode=mode,
            pa_dc_power_w=pa_dc_power_w,
            power_reference_plane=power_reference_plane,
            recorded_at=recorded_at,
            reflection_phase_deg=reflection_phase_deg,
            source=source,
            supply_v=supply_v,
            temperature_c=temperature_c,
            version=version,
            vswr=vswr,
            request_options=request_options,
        )
        return _response.data
