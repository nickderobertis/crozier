

import typing

import httpx
from . import core
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.all_labels_response import AllLabelsResponse
from .types.analysis_field_catalog import AnalysisFieldCatalog
from .types.analysis_fields_request_selection import AnalysisFieldsRequestSelection
from .types.analysis_grain import AnalysisGrain
from .types.analysis_query_request_selection import AnalysisQueryRequestSelection
from .types.analysis_query_spec import AnalysisQuerySpec
from .types.analysis_result import AnalysisResult
from .types.branch_list_response import BranchListResponse
from .types.chart_spec import ChartSpec
from .types.csv_export_request_selection import CsvExportRequestSelection
from .types.dashboard import Dashboard
from .types.dashboard_content_selection import DashboardContentSelection
from .types.dashboard_summary import DashboardSummary
from .types.debug_logs_response import DebugLogsResponse
from .types.dimension_filter import DimensionFilter
from .types.eval_logs_response import EvalLogsResponse
from .types.eval_report_response import EvalReportResponse
from .types.evaluation_cost import EvaluationCost
from .types.export_frame import ExportFrame
from .types.export_preview_request_selection import ExportPreviewRequestSelection
from .types.filterable_knobs_response import FilterableKnobsResponse
from .types.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get_request_format import (
    GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat,
)
from .types.health_response import HealthResponse
from .types.import_bundle_response import ImportBundleResponse
from .types.knobs_content_response import KnobsContentResponse
from .types.label_description import LabelDescription
from .types.label_descriptions_response import LabelDescriptionsResponse
from .types.measurement import Measurement
from .types.multi_run_export_preview import MultiRunExportPreview
from .types.note_response import NoteResponse
from .types.raw_export_request_selection import RawExportRequestSelection
from .types.run_detail_response import RunDetailResponse
from .types.run_list_response import RunListResponse
from .types.run_status import RunStatus
from .types.scenarios_response import ScenariosResponse
from .types.server_config_response import ServerConfigResponse
from .types.start_evaluation_response import StartEvaluationResponse
from .types.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get_response import (
    StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse,
)
from .types.thread_export import ThreadExport
from .types.update_evaluation_response import UpdateEvaluationResponse
from .types.update_labels_response import UpdateLabelsResponse
from .types.update_note_response import UpdateNoteResponse
from .types.who_am_i_response import WhoAmIResponse


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def list_runs_api_g_group_slug_runs_get(
        self,
        group_slug: str,
        *,
        scenario: typing.Optional[typing.Sequence[str]] = None,
        contains_agent_id: typing.Optional[str] = None,
        status: typing.Optional[RunStatus] = None,
        labels: typing.Optional[typing.Sequence[str]] = None,
        run_id_contains: typing.Optional[str] = None,
        knob: typing.Optional[typing.Sequence[str]] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunListResponse:
        """
        List one keyset page of simulation runs owned by the active group, newest-first.

        Filters: ``scenario`` keeps runs in any of the listed scenarios (OR
        semantics); ``labels`` keeps runs carrying every listed label (AND
        semantics); ``run_id_contains`` keeps runs whose ``scenario/run_dir_name``
        id contains the substring (case-insensitive); ``status`` restricts to a
        final status; ``contains_agent_id`` keeps runs that registered that agent
        (used by the cross-run replace-agent picker); each ``knob`` is one
        ``<knob><operator><value>`` condition on the run's recorded
        ``scenario_config``, such as ``round_time_budget_seconds>=200`` or
        ``postmortem_enabled=true``, and every one must hold. Paging is keyset: pass the
        previous response's ``next_cursor`` as ``cursor`` for the next page (omit
        for the first page); ``limit`` caps the page size and ``total`` is the count
        matching the filters before paging.

        Parameters
        ----------
        group_slug : str

        scenario : typing.Optional[typing.Sequence[str]]

        contains_agent_id : typing.Optional[str]

        status : typing.Optional[RunStatus]

        labels : typing.Optional[typing.Sequence[str]]

        run_id_contains : typing.Optional[str]

        knob : typing.Optional[typing.Sequence[str]]

        cursor : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_runs_api_g_group_slug_runs_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_runs_api_g_group_slug_runs_get(
            group_slug,
            scenario=scenario,
            contains_agent_id=contains_agent_id,
            status=status,
            labels=labels,
            run_id_contains=run_id_contains,
            knob=knob,
            cursor=cursor,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_branches_api_g_group_slug_branches_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchListResponse:
        """
        List every run that has derived children, newest parent first.

        Powers the branches view. Only the parent runs are enriched into summaries
        (there are far fewer parents than derivations), so this never enumerates
        the whole run set. Each entry carries the source run and its child count.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_branches_api_g_group_slug_branches_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_branches_api_g_group_slug_branches_get(
            group_slug, request_options=request_options
        )
        return _response.data

    def get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunDetailResponse:
        """
        Get full detail for a specific simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunDetailResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stop the simulation if still running, then move the run directory to trash.

        Reversible: the run's files are moved into ``{runs_dir}/_trash/`` rather
        than removed, so a deletion can be undone by moving the directory back and
        re-registering it. The Postgres index row is deleted so the run no longer
        appears in listings.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        agent_id: str,
        *,
        round: typing.Optional[int] = None,
        format: typing.Optional[
            GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat
        ] = None,
        include_thinking: typing.Optional[bool] = None,
        flatten_tools: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadExport:
        """
        Export one agent's reconstructed thread as a drop-in provider-native request body.

        ``round`` is the exclusive cutoff (rounds ``1..round-1``; omit for the full
        end-of-run thread); ``format`` defaults to the format matching the agent's
        own provider. The returned ``request`` is a ready-to-POST Anthropic/OpenAI
        body — the caller appends their own trailing user message (and ``max_tokens``
        for Anthropic) and sends it to the provider.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        agent_id : str

        round : typing.Optional[int]

        format : typing.Optional[GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat]

        include_thinking : typing.Optional[bool]

        flatten_tools : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadExport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
            agent_id="agent_id",
        )
        """
        _response = self._raw_client.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
            group_slug,
            scenario,
            run_dir_name,
            agent_id,
            round=round,
            format=format,
            include_thinking=include_thinking,
            flatten_tools=flatten_tools,
            request_options=request_options,
        )
        return _response.data

    def get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[EvalReportResponse]:
        """
        Return only the evaluation report for a run, or null if it has not been evaluated.

        Lighter than the full run-detail endpoint — used by the runs list to lazy-load
        measurements on hover without pulling messages, reasoning, or tool use.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[EvalReportResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        simulation_id: str,
        scenario_name: str,
        measurements: typing.Sequence[Measurement],
        evaluation_cost: EvaluationCost,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateEvaluationResponse:
        """
        Replace the saved evaluation report for a simulation run on disk.

        Used by ``glossogen sync-metadata-to-prod`` to push freshly-evaluated
        measurements onto runs that already exist on the remote without
        re-uploading the full bundle. The PUT is a full replace — every
        existing measurement is overwritten with the body. After writing the
        file the row's ``evaluation_content_hash`` is refreshed so that later
        sync passes can detect drift cheaply from the paginated runs list.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        simulation_id : str

        scenario_name : str

        measurements : typing.Sequence[Measurement]

        evaluation_cost : EvaluationCost

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateEvaluationResponse
            Successful Response

        Examples
        --------
        from fern import (
            AgentObservation,
            EvaluationCost,
            EvaluationTokenUsage,
            FernApi,
            Measurement,
            RoundObservation,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
            simulation_id="simulation_id",
            scenario_name="scenario_name",
            measurements=[
                Measurement(
                    metric_name="metric_name",
                    score=1.1,
                    score_unit="score_unit",
                    summary="summary",
                    per_round=[
                        RoundObservation(
                            round_number=1,
                            value=1.1,
                            note="note",
                        )
                    ],
                    per_agent=[
                        AgentObservation(
                            agent_id="agent_id",
                            value=1.1,
                            note="note",
                        )
                    ],
                )
            ],
            evaluation_cost=EvaluationCost(
                usage=EvaluationTokenUsage(
                    input_tokens=1,
                    output_tokens=1,
                    cache_read_input_tokens=1,
                    cache_creation_input_tokens=1,
                ),
                estimated_cost_usd=1.1,
                model="model",
                provider_name="provider_name",
            ),
        )
        """
        _response = self._raw_client.update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
            group_slug,
            scenario,
            run_dir_name,
            simulation_id=simulation_id,
            scenario_name=scenario_name,
            measurements=measurements,
            evaluation_cost=evaluation_cost,
            request_options=request_options,
        )
        return _response.data

    def get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvalLogsResponse:
        """
        Return the contents of the evaluation stdout log file.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvalLogsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DebugLogsResponse:
        """
        Return the debug log entries for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugLogsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stop a running simulation by sending SIGTERM to its process.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        model: str,
        provider: str,
        metrics: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartEvaluationResponse:
        """
        Launch an evaluation subprocess for a completed simulation run.

        Validates that the run exists and is complete, that no evaluation is
        already in progress, and that the requested metrics and provider
        are valid. Launches ``python -m glossogen evaluate`` as a detached
        background process. Rejected with 403 when evaluations are disabled
        via the ``ENABLE_EVALUATIONS`` env var.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        model : str

        provider : str

        metrics : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartEvaluationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
            model="model",
            provider="provider",
            metrics=["metrics"],
        )
        """
        _response = self._raw_client.start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
            group_slug,
            scenario,
            run_dir_name,
            model=model,
            provider=provider,
            metrics=metrics,
            request_options=request_options,
        )
        return _response.data

    def stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse:
        """
        Stream simulation events as Server-Sent Events.

        Only available for live simulations (detected via stream.json manifest).
        Proxies SSE from the simulation's embedded server. Returns 404 if the
        run is not found, and 409 if the simulation is not currently running.

        The SSE ``data`` field of each frame contains a JSON object conforming to
        one of the SSEEvent union members, discriminated by the ``event_type`` field.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse
            SSE event stream. Each SSE frame has an `event` field matching the event_type discriminator and a `data` field containing the JSON payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateLabelsResponse:
        """
        Set labels for a simulation run, replacing any existing labels.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateLabelsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
            labels=["labels"],
        )
        """
        _response = self._raw_client.update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
            group_slug, scenario, run_dir_name, labels=labels, request_options=request_options
        )
        return _response.data

    def get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NoteResponse:
        """
        Get the note content for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NoteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateNoteResponse:
        """
        Set or update the note for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateNoteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
            content="content",
        )
        """
        _response = self._raw_client.update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
            group_slug, scenario, run_dir_name, content=content, request_options=request_options
        )
        return _response.data

    def list_all_labels_api_g_group_slug_labels_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AllLabelsResponse:
        """
        Get all unique labels across the active group's simulation runs.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllLabelsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_all_labels_api_g_group_slug_labels_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_all_labels_api_g_group_slug_labels_get(
            group_slug, request_options=request_options
        )
        return _response.data

    def export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        channel_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a formatted PDF document.

        Generates a PDF containing messages, reasoning, and tool calls
        grouped by round and turn. Optionally filters to a single channel.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        channel_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            PDF document of the simulation run.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
            group_slug, scenario, run_dir_name, channel_id=channel_id, request_options=request_options
        )
        return _response.data

    def export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a tar.gz bundle.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Tar.gz bundle of the simulation run.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a ``{run_dir_name}.zip`` for manual extraction.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zip archive of the simulation run, nested under a run-id folder.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
            group_slug="group_slug",
            scenario="scenario",
            run_dir_name="run_dir_name",
        )
        """
        _response = self._raw_client.export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    def import_run_bundle_api_g_group_slug_runs_import_post(
        self, group_slug: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportBundleResponse:
        """
        Import a simulation run from an exported bundle tar.gz.

        Idempotent: if a run with the same run_id already exists, returns the
        existing run without re-importing.

        Parameters
        ----------
        group_slug : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportBundleResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.import_run_bundle_api_g_group_slug_runs_import_post(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.import_run_bundle_api_g_group_slug_runs_import_post(
            group_slug, file=file, request_options=request_options
        )
        return _response.data

    def preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
        self,
        group_slug: str,
        *,
        selection: ExportPreviewRequestSelection,
        include_raw_size_estimate: bool,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MultiRunExportPreview:
        """
        Describe what a selection would export, without building anything.

        Parameters
        ----------
        group_slug : str

        selection : ExportPreviewRequestSelection

        include_raw_size_estimate : bool

        include_logs : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MultiRunExportPreview
            Successful Response

        Examples
        --------
        from fern import ExportPreviewRequestSelection_Explicit, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
            group_slug="group_slug",
            selection=ExportPreviewRequestSelection_Explicit(
                run_ids=["run_ids"],
            ),
            include_raw_size_estimate=True,
            include_logs=True,
        )
        """
        _response = self._raw_client.preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
            group_slug,
            selection=selection,
            include_raw_size_estimate=include_raw_size_estimate,
            include_logs=include_logs,
            request_options=request_options,
        )
        return _response.data

    def export_runs_raw_api_g_group_slug_runs_export_raw_post(
        self,
        group_slug: str,
        *,
        selection: RawExportRequestSelection,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export the selected runs' folders as one zip.

        Parameters
        ----------
        group_slug : str

        selection : RawExportRequestSelection

        include_logs : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zip of the selected run folders, nested per scenario and run.

        Examples
        --------
        from fern import FernApi, RawExportRequestSelection_Explicit

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.export_runs_raw_api_g_group_slug_runs_export_raw_post(
            group_slug="group_slug",
            selection=RawExportRequestSelection_Explicit(
                run_ids=["run_ids"],
            ),
            include_logs=True,
        )
        """
        _response = self._raw_client.export_runs_raw_api_g_group_slug_runs_export_raw_post(
            group_slug, selection=selection, include_logs=include_logs, request_options=request_options
        )
        return _response.data

    def export_runs_csv_api_g_group_slug_runs_export_csv_post(
        self,
        group_slug: str,
        *,
        selection: CsvExportRequestSelection,
        frames: typing.Sequence[ExportFrame],
        columns: typing.Sequence[str],
        metrics: typing.Sequence[str],
        repeat_run_columns: bool,
        include_metric_summaries: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export the selected runs as CSV tables.

        Parameters
        ----------
        group_slug : str

        selection : CsvExportRequestSelection

        frames : typing.Sequence[ExportFrame]

        columns : typing.Sequence[str]

        metrics : typing.Sequence[str]

        repeat_run_columns : bool

        include_metric_summaries : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            One CSV when a single table was asked for, otherwise a zip of them.

        Examples
        --------
        from fern import CsvExportRequestSelection_Explicit, ExportFrame, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.export_runs_csv_api_g_group_slug_runs_export_csv_post(
            group_slug="group_slug",
            selection=CsvExportRequestSelection_Explicit(
                run_ids=["run_ids"],
            ),
            frames=[ExportFrame.RUN_LEVEL],
            columns=["columns"],
            metrics=["metrics"],
            repeat_run_columns=True,
            include_metric_summaries=True,
        )
        """
        _response = self._raw_client.export_runs_csv_api_g_group_slug_runs_export_csv_post(
            group_slug,
            selection=selection,
            frames=frames,
            columns=columns,
            metrics=metrics,
            repeat_run_columns=repeat_run_columns,
            include_metric_summaries=include_metric_summaries,
            request_options=request_options,
        )
        return _response.data

    def analysis_fields_api_g_group_slug_runs_analysis_fields_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisFieldsRequestSelection,
        grain: AnalysisGrain,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisFieldCatalog:
        """
        Describe what this selection can be grouped, filtered, and measured by.

        Parameters
        ----------
        group_slug : str

        selection : AnalysisFieldsRequestSelection

        grain : AnalysisGrain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisFieldCatalog
            Successful Response

        Examples
        --------
        from fern import AnalysisFieldsRequestSelection_Explicit, AnalysisGrain, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analysis_fields_api_g_group_slug_runs_analysis_fields_post(
            group_slug="group_slug",
            selection=AnalysisFieldsRequestSelection_Explicit(
                run_ids=["run_ids"],
            ),
            grain=AnalysisGrain.RUN,
        )
        """
        _response = self._raw_client.analysis_fields_api_g_group_slug_runs_analysis_fields_post(
            group_slug, selection=selection, grain=grain, request_options=request_options
        )
        return _response.data

    def analysis_query_api_g_group_slug_runs_analysis_query_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisQueryRequestSelection,
        query: AnalysisQuerySpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisResult:
        """
        Group and aggregate this selection, one row per group.

        Parameters
        ----------
        group_slug : str

        selection : AnalysisQueryRequestSelection

        query : AnalysisQuerySpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResult
            Successful Response

        Examples
        --------
        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQueryRequestSelection_Explicit,
            AnalysisQuerySpec,
            DimensionFilter,
            FernApi,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.analysis_query_api_g_group_slug_runs_analysis_query_post(
            group_slug="group_slug",
            selection=AnalysisQueryRequestSelection_Explicit(
                run_ids=["run_ids"],
            ),
            query=AnalysisQuerySpec(
                grain=AnalysisGrain.RUN,
                filters=[
                    DimensionFilter(
                        key="key",
                        operator=FilterOperator.IN,
                        values=["values"],
                    )
                ],
                group_by=["group_by"],
                measures=[
                    MeasureSpec(
                        source=MeasureSource.METRIC,
                        key="key",
                        aggregate=Aggregate.MEAN,
                    )
                ],
                sort=ResultSort.GROUP,
                sort_measure_index=1,
                limit=1,
            ),
        )
        """
        _response = self._raw_client.analysis_query_api_g_group_slug_runs_analysis_query_post(
            group_slug, selection=selection, query=query, request_options=request_options
        )
        return _response.data

    def list_dashboards_api_g_group_slug_dashboards_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DashboardSummary]:
        """
        List the group's dashboards, most recently updated first.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DashboardSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_dashboards_api_g_group_slug_dashboards_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_dashboards_api_g_group_slug_dashboards_get(
            group_slug, request_options=request_options
        )
        return _response.data

    def create_dashboard_api_g_group_slug_dashboards_post(
        self,
        group_slug: str,
        *,
        name: str,
        description: str,
        selection: DashboardContentSelection,
        filters: typing.Sequence[DimensionFilter],
        charts: typing.Sequence[ChartSpec],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Save a new dashboard for the group.

        Parameters
        ----------
        group_slug : str

        name : str

        description : str

        selection : DashboardContentSelection

        filters : typing.Sequence[DimensionFilter]

        charts : typing.Sequence[ChartSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQuerySpec,
            ChartEncoding,
            ChartKind,
            ChartSpec,
            DashboardContentSelection_Explicit,
            DimensionFilter,
            FernApi,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_dashboard_api_g_group_slug_dashboards_post(
            group_slug="group_slug",
            name="name",
            description="description",
            selection=DashboardContentSelection_Explicit(
                run_ids=["run_ids"],
            ),
            filters=[
                DimensionFilter(
                    key="key",
                    operator=FilterOperator.IN,
                    values=["values"],
                )
            ],
            charts=[
                ChartSpec(
                    chart_id="chart_id",
                    title="title",
                    kind=ChartKind.BAR,
                    query=AnalysisQuerySpec(
                        grain=AnalysisGrain.RUN,
                        filters=[
                            DimensionFilter(
                                key="key",
                                operator=FilterOperator.IN,
                                values=["values"],
                            )
                        ],
                        group_by=["group_by"],
                        measures=[
                            MeasureSpec(
                                source=MeasureSource.METRIC,
                                key="key",
                                aggregate=Aggregate.MEAN,
                            )
                        ],
                        sort=ResultSort.GROUP,
                        sort_measure_index=1,
                        limit=1,
                    ),
                    encoding=ChartEncoding(
                        measure_index=1,
                        y_measure_index=1,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.create_dashboard_api_g_group_slug_dashboards_post(
            group_slug,
            name=name,
            description=description,
            selection=selection,
            filters=filters,
            charts=charts,
            request_options=request_options,
        )
        return _response.data

    def get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Dashboard:
        """
        Read one of the group's dashboards.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
            group_slug="group_slug",
            dashboard_id="dashboard_id",
        )
        """
        _response = self._raw_client.get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
            group_slug, dashboard_id, request_options=request_options
        )
        return _response.data

    def update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
        self,
        group_slug: str,
        dashboard_id: str,
        *,
        name: str,
        description: str,
        selection: DashboardContentSelection,
        filters: typing.Sequence[DimensionFilter],
        charts: typing.Sequence[ChartSpec],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Replace a dashboard's name, description, selection, filters, and charts.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

        name : str

        description : str

        selection : DashboardContentSelection

        filters : typing.Sequence[DimensionFilter]

        charts : typing.Sequence[ChartSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQuerySpec,
            ChartEncoding,
            ChartKind,
            ChartSpec,
            DashboardContentSelection_Explicit,
            DimensionFilter,
            FernApi,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
            group_slug="group_slug",
            dashboard_id="dashboard_id",
            name="name",
            description="description",
            selection=DashboardContentSelection_Explicit(
                run_ids=["run_ids"],
            ),
            filters=[
                DimensionFilter(
                    key="key",
                    operator=FilterOperator.IN,
                    values=["values"],
                )
            ],
            charts=[
                ChartSpec(
                    chart_id="chart_id",
                    title="title",
                    kind=ChartKind.BAR,
                    query=AnalysisQuerySpec(
                        grain=AnalysisGrain.RUN,
                        filters=[
                            DimensionFilter(
                                key="key",
                                operator=FilterOperator.IN,
                                values=["values"],
                            )
                        ],
                        group_by=["group_by"],
                        measures=[
                            MeasureSpec(
                                source=MeasureSource.METRIC,
                                key="key",
                                aggregate=Aggregate.MEAN,
                            )
                        ],
                        sort=ResultSort.GROUP,
                        sort_measure_index=1,
                        limit=1,
                    ),
                    encoding=ChartEncoding(
                        measure_index=1,
                        y_measure_index=1,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
            group_slug,
            dashboard_id,
            name=name,
            description=description,
            selection=selection,
            filters=filters,
            charts=charts,
            request_options=request_options,
        )
        return _response.data

    def delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete one of the group's dashboards.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
            group_slug="group_slug",
            dashboard_id="dashboard_id",
        )
        """
        _response = self._raw_client.delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
            group_slug, dashboard_id, request_options=request_options
        )
        return _response.data

    def list_label_descriptions_api_g_group_slug_labels_descriptions_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LabelDescriptionsResponse:
        """
        List the group's label descriptions, sorted by label.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabelDescriptionsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_label_descriptions_api_g_group_slug_labels_descriptions_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_label_descriptions_api_g_group_slug_labels_descriptions_get(
            group_slug, request_options=request_options
        )
        return _response.data

    def set_label_description_api_g_group_slug_labels_descriptions_put(
        self, group_slug: str, *, label: str, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LabelDescription:
        """
        Record what a label means, replacing any previous description of it.

        Parameters
        ----------
        group_slug : str

        label : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabelDescription
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.set_label_description_api_g_group_slug_labels_descriptions_put(
            group_slug="group_slug",
            label="label",
            description="description",
        )
        """
        _response = self._raw_client.set_label_description_api_g_group_slug_labels_descriptions_put(
            group_slug, label=label, description=description, request_options=request_options
        )
        return _response.data

    def delete_label_description_api_g_group_slug_labels_descriptions_delete(
        self, group_slug: str, *, label: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a label's description.

        Parameters
        ----------
        group_slug : str

        label : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_label_description_api_g_group_slug_labels_descriptions_delete(
            group_slug="group_slug",
            label="label",
        )
        """
        _response = self._raw_client.delete_label_description_api_g_group_slug_labels_descriptions_delete(
            group_slug, label=label, request_options=request_options
        )
        return _response.data

    def list_scenarios_api_g_group_slug_scenarios_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScenariosResponse:
        """
        List all available scenarios with their knobs files and supported providers.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScenariosResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_scenarios_api_g_group_slug_scenarios_get(
            group_slug="group_slug",
        )
        """
        _response = self._raw_client.list_scenarios_api_g_group_slug_scenarios_get(
            group_slug, request_options=request_options
        )
        return _response.data

    def get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
        self, group_slug: str, scenario_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterableKnobsResponse:
        """
        List the scenario's scalar knobs, which are the ones the runs list can filter on.

        Each carries the type its filter control should offer: a number takes the
        ordering operators, a boolean takes true or false, an enum takes one of its
        own values. Knobs holding a list or a mapping are not listed.

        Parameters
        ----------
        group_slug : str

        scenario_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterableKnobsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
            group_slug="group_slug",
            scenario_name="scenario_name",
        )
        """
        _response = self._raw_client.get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
            group_slug, scenario_name, request_options=request_options
        )
        return _response.data

    def get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
        self,
        group_slug: str,
        scenario_name: str,
        knobs_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KnobsContentResponse:
        """
        Return the contents of one of a scenario's knobs presets.

        Parameters
        ----------
        group_slug : str

        scenario_name : str

        knobs_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KnobsContentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
            group_slug="group_slug",
            scenario_name="scenario_name",
            knobs_name="knobs_name",
        )
        """
        _response = self._raw_client.get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
            group_slug, scenario_name, knobs_name, request_options=request_options
        )
        return _response.data

    def whoami_mcp_whoami_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WhoAmIResponse:
        """
        Return the group bound to the calling OAuth access token.

        Lets the CLI learn its ``group_slug`` after the OAuth exchange so it can store it
        in ``~/.glossogen/credentials.json`` and address per-group REST endpoints without
        prompting the user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoAmIResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.whoami_mcp_whoami_get()
        """
        _response = self._raw_client.whoami_mcp_whoami_get(request_options=request_options)
        return _response.data

    def health_api_health_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthResponse:
        """
        Health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.health_api_health_get()
        """
        _response = self._raw_client.health_api_health_get(request_options=request_options)
        return _response.data

    def server_config_api_server_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerConfigResponse:
        """
        Public server feature flags consumed by the frontend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerConfigResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.server_config_api_server_config_get()
        """
        _response = self._raw_client.server_config_api_server_config_get(request_options=request_options)
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def list_runs_api_g_group_slug_runs_get(
        self,
        group_slug: str,
        *,
        scenario: typing.Optional[typing.Sequence[str]] = None,
        contains_agent_id: typing.Optional[str] = None,
        status: typing.Optional[RunStatus] = None,
        labels: typing.Optional[typing.Sequence[str]] = None,
        run_id_contains: typing.Optional[str] = None,
        knob: typing.Optional[typing.Sequence[str]] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunListResponse:
        """
        List one keyset page of simulation runs owned by the active group, newest-first.

        Filters: ``scenario`` keeps runs in any of the listed scenarios (OR
        semantics); ``labels`` keeps runs carrying every listed label (AND
        semantics); ``run_id_contains`` keeps runs whose ``scenario/run_dir_name``
        id contains the substring (case-insensitive); ``status`` restricts to a
        final status; ``contains_agent_id`` keeps runs that registered that agent
        (used by the cross-run replace-agent picker); each ``knob`` is one
        ``<knob><operator><value>`` condition on the run's recorded
        ``scenario_config``, such as ``round_time_budget_seconds>=200`` or
        ``postmortem_enabled=true``, and every one must hold. Paging is keyset: pass the
        previous response's ``next_cursor`` as ``cursor`` for the next page (omit
        for the first page); ``limit`` caps the page size and ``total`` is the count
        matching the filters before paging.

        Parameters
        ----------
        group_slug : str

        scenario : typing.Optional[typing.Sequence[str]]

        contains_agent_id : typing.Optional[str]

        status : typing.Optional[RunStatus]

        labels : typing.Optional[typing.Sequence[str]]

        run_id_contains : typing.Optional[str]

        knob : typing.Optional[typing.Sequence[str]]

        cursor : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_runs_api_g_group_slug_runs_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runs_api_g_group_slug_runs_get(
            group_slug,
            scenario=scenario,
            contains_agent_id=contains_agent_id,
            status=status,
            labels=labels,
            run_id_contains=run_id_contains,
            knob=knob,
            cursor=cursor,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_branches_api_g_group_slug_branches_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchListResponse:
        """
        List every run that has derived children, newest parent first.

        Powers the branches view. Only the parent runs are enriched into summaries
        (there are far fewer parents than derivations), so this never enumerates
        the whole run set. Each entry carries the source run and its child count.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_branches_api_g_group_slug_branches_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_branches_api_g_group_slug_branches_get(
            group_slug, request_options=request_options
        )
        return _response.data

    async def get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunDetailResponse:
        """
        Get full detail for a specific simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunDetailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stop the simulation if still running, then move the run directory to trash.

        Reversible: the run's files are moved into ``{runs_dir}/_trash/`` rather
        than removed, so a deletion can be undone by moving the directory back and
        re-registering it. The Postgres index row is deleted so the run no longer
        appears in listings.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        agent_id: str,
        *,
        round: typing.Optional[int] = None,
        format: typing.Optional[
            GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat
        ] = None,
        include_thinking: typing.Optional[bool] = None,
        flatten_tools: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadExport:
        """
        Export one agent's reconstructed thread as a drop-in provider-native request body.

        ``round`` is the exclusive cutoff (rounds ``1..round-1``; omit for the full
        end-of-run thread); ``format`` defaults to the format matching the agent's
        own provider. The returned ``request`` is a ready-to-POST Anthropic/OpenAI
        body — the caller appends their own trailing user message (and ``max_tokens``
        for Anthropic) and sends it to the provider.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        agent_id : str

        round : typing.Optional[int]

        format : typing.Optional[GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat]

        include_thinking : typing.Optional[bool]

        flatten_tools : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadExport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
                agent_id="agent_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
            group_slug,
            scenario,
            run_dir_name,
            agent_id,
            round=round,
            format=format,
            include_thinking=include_thinking,
            flatten_tools=flatten_tools,
            request_options=request_options,
        )
        return _response.data

    async def get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[EvalReportResponse]:
        """
        Return only the evaluation report for a run, or null if it has not been evaluated.

        Lighter than the full run-detail endpoint — used by the runs list to lazy-load
        measurements on hover without pulling messages, reasoning, or tool use.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[EvalReportResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
                group_slug, scenario, run_dir_name, request_options=request_options
            )
        )
        return _response.data

    async def update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        simulation_id: str,
        scenario_name: str,
        measurements: typing.Sequence[Measurement],
        evaluation_cost: EvaluationCost,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateEvaluationResponse:
        """
        Replace the saved evaluation report for a simulation run on disk.

        Used by ``glossogen sync-metadata-to-prod`` to push freshly-evaluated
        measurements onto runs that already exist on the remote without
        re-uploading the full bundle. The PUT is a full replace — every
        existing measurement is overwritten with the body. After writing the
        file the row's ``evaluation_content_hash`` is refreshed so that later
        sync passes can detect drift cheaply from the paginated runs list.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        simulation_id : str

        scenario_name : str

        measurements : typing.Sequence[Measurement]

        evaluation_cost : EvaluationCost

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateEvaluationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AgentObservation,
            AsyncFernApi,
            EvaluationCost,
            EvaluationTokenUsage,
            Measurement,
            RoundObservation,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
                simulation_id="simulation_id",
                scenario_name="scenario_name",
                measurements=[
                    Measurement(
                        metric_name="metric_name",
                        score=1.1,
                        score_unit="score_unit",
                        summary="summary",
                        per_round=[
                            RoundObservation(
                                round_number=1,
                                value=1.1,
                                note="note",
                            )
                        ],
                        per_agent=[
                            AgentObservation(
                                agent_id="agent_id",
                                value=1.1,
                                note="note",
                            )
                        ],
                    )
                ],
                evaluation_cost=EvaluationCost(
                    usage=EvaluationTokenUsage(
                        input_tokens=1,
                        output_tokens=1,
                        cache_read_input_tokens=1,
                        cache_creation_input_tokens=1,
                    ),
                    estimated_cost_usd=1.1,
                    model="model",
                    provider_name="provider_name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
            group_slug,
            scenario,
            run_dir_name,
            simulation_id=simulation_id,
            scenario_name=scenario_name,
            measurements=measurements,
            evaluation_cost=evaluation_cost,
            request_options=request_options,
        )
        return _response.data

    async def get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvalLogsResponse:
        """
        Return the contents of the evaluation stdout log file.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvalLogsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DebugLogsResponse:
        """
        Return the debug log entries for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugLogsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stop a running simulation by sending SIGTERM to its process.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        model: str,
        provider: str,
        metrics: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartEvaluationResponse:
        """
        Launch an evaluation subprocess for a completed simulation run.

        Validates that the run exists and is complete, that no evaluation is
        already in progress, and that the requested metrics and provider
        are valid. Launches ``python -m glossogen evaluate`` as a detached
        background process. Rejected with 403 when evaluations are disabled
        via the ``ENABLE_EVALUATIONS`` env var.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        model : str

        provider : str

        metrics : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartEvaluationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
                model="model",
                provider="provider",
                metrics=["metrics"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
            group_slug,
            scenario,
            run_dir_name,
            model=model,
            provider=provider,
            metrics=metrics,
            request_options=request_options,
        )
        return _response.data

    async def stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse:
        """
        Stream simulation events as Server-Sent Events.

        Only available for live simulations (detected via stream.json manifest).
        Proxies SSE from the simulation's embedded server. Returns 404 if the
        run is not found, and 409 if the simulation is not currently running.

        The SSE ``data`` field of each frame contains a JSON object conforming to
        one of the SSEEvent union members, discriminated by the ``event_type`` field.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse
            SSE event stream. Each SSE frame has an `event` field matching the event_type discriminator and a `data` field containing the JSON payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateLabelsResponse:
        """
        Set labels for a simulation run, replacing any existing labels.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateLabelsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
                labels=["labels"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
            group_slug, scenario, run_dir_name, labels=labels, request_options=request_options
        )
        return _response.data

    async def get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NoteResponse:
        """
        Get the note content for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NoteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateNoteResponse:
        """
        Set or update the note for a simulation run.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateNoteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
            group_slug, scenario, run_dir_name, content=content, request_options=request_options
        )
        return _response.data

    async def list_all_labels_api_g_group_slug_labels_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AllLabelsResponse:
        """
        Get all unique labels across the active group's simulation runs.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllLabelsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_all_labels_api_g_group_slug_labels_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_labels_api_g_group_slug_labels_get(
            group_slug, request_options=request_options
        )
        return _response.data

    async def export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        channel_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a formatted PDF document.

        Generates a PDF containing messages, reasoning, and tool calls
        grouped by round and turn. Optionally filters to a single channel.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        channel_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            PDF document of the simulation run.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
            group_slug, scenario, run_dir_name, channel_id=channel_id, request_options=request_options
        )
        return _response.data

    async def export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a tar.gz bundle.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Tar.gz bundle of the simulation run.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
                group_slug, scenario, run_dir_name, request_options=request_options
            )
        )
        return _response.data

    async def export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export a simulation run as a ``{run_dir_name}.zip`` for manual extraction.

        Parameters
        ----------
        group_slug : str

        scenario : str

        run_dir_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zip archive of the simulation run, nested under a run-id folder.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
                group_slug="group_slug",
                scenario="scenario",
                run_dir_name="run_dir_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
            group_slug, scenario, run_dir_name, request_options=request_options
        )
        return _response.data

    async def import_run_bundle_api_g_group_slug_runs_import_post(
        self, group_slug: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportBundleResponse:
        """
        Import a simulation run from an exported bundle tar.gz.

        Idempotent: if a run with the same run_id already exists, returns the
        existing run without re-importing.

        Parameters
        ----------
        group_slug : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportBundleResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.import_run_bundle_api_g_group_slug_runs_import_post(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_run_bundle_api_g_group_slug_runs_import_post(
            group_slug, file=file, request_options=request_options
        )
        return _response.data

    async def preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
        self,
        group_slug: str,
        *,
        selection: ExportPreviewRequestSelection,
        include_raw_size_estimate: bool,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MultiRunExportPreview:
        """
        Describe what a selection would export, without building anything.

        Parameters
        ----------
        group_slug : str

        selection : ExportPreviewRequestSelection

        include_raw_size_estimate : bool

        include_logs : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MultiRunExportPreview
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ExportPreviewRequestSelection_Explicit

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
                group_slug="group_slug",
                selection=ExportPreviewRequestSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                include_raw_size_estimate=True,
                include_logs=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
            group_slug,
            selection=selection,
            include_raw_size_estimate=include_raw_size_estimate,
            include_logs=include_logs,
            request_options=request_options,
        )
        return _response.data

    async def export_runs_raw_api_g_group_slug_runs_export_raw_post(
        self,
        group_slug: str,
        *,
        selection: RawExportRequestSelection,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export the selected runs' folders as one zip.

        Parameters
        ----------
        group_slug : str

        selection : RawExportRequestSelection

        include_logs : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zip of the selected run folders, nested per scenario and run.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RawExportRequestSelection_Explicit

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export_runs_raw_api_g_group_slug_runs_export_raw_post(
                group_slug="group_slug",
                selection=RawExportRequestSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                include_logs=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_runs_raw_api_g_group_slug_runs_export_raw_post(
            group_slug, selection=selection, include_logs=include_logs, request_options=request_options
        )
        return _response.data

    async def export_runs_csv_api_g_group_slug_runs_export_csv_post(
        self,
        group_slug: str,
        *,
        selection: CsvExportRequestSelection,
        frames: typing.Sequence[ExportFrame],
        columns: typing.Sequence[str],
        metrics: typing.Sequence[str],
        repeat_run_columns: bool,
        include_metric_summaries: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export the selected runs as CSV tables.

        Parameters
        ----------
        group_slug : str

        selection : CsvExportRequestSelection

        frames : typing.Sequence[ExportFrame]

        columns : typing.Sequence[str]

        metrics : typing.Sequence[str]

        repeat_run_columns : bool

        include_metric_summaries : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            One CSV when a single table was asked for, otherwise a zip of them.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CsvExportRequestSelection_Explicit, ExportFrame

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.export_runs_csv_api_g_group_slug_runs_export_csv_post(
                group_slug="group_slug",
                selection=CsvExportRequestSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                frames=[ExportFrame.RUN_LEVEL],
                columns=["columns"],
                metrics=["metrics"],
                repeat_run_columns=True,
                include_metric_summaries=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_runs_csv_api_g_group_slug_runs_export_csv_post(
            group_slug,
            selection=selection,
            frames=frames,
            columns=columns,
            metrics=metrics,
            repeat_run_columns=repeat_run_columns,
            include_metric_summaries=include_metric_summaries,
            request_options=request_options,
        )
        return _response.data

    async def analysis_fields_api_g_group_slug_runs_analysis_fields_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisFieldsRequestSelection,
        grain: AnalysisGrain,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisFieldCatalog:
        """
        Describe what this selection can be grouped, filtered, and measured by.

        Parameters
        ----------
        group_slug : str

        selection : AnalysisFieldsRequestSelection

        grain : AnalysisGrain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisFieldCatalog
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AnalysisFieldsRequestSelection_Explicit,
            AnalysisGrain,
            AsyncFernApi,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analysis_fields_api_g_group_slug_runs_analysis_fields_post(
                group_slug="group_slug",
                selection=AnalysisFieldsRequestSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                grain=AnalysisGrain.RUN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analysis_fields_api_g_group_slug_runs_analysis_fields_post(
            group_slug, selection=selection, grain=grain, request_options=request_options
        )
        return _response.data

    async def analysis_query_api_g_group_slug_runs_analysis_query_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisQueryRequestSelection,
        query: AnalysisQuerySpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisResult:
        """
        Group and aggregate this selection, one row per group.

        Parameters
        ----------
        group_slug : str

        selection : AnalysisQueryRequestSelection

        query : AnalysisQuerySpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQueryRequestSelection_Explicit,
            AnalysisQuerySpec,
            AsyncFernApi,
            DimensionFilter,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.analysis_query_api_g_group_slug_runs_analysis_query_post(
                group_slug="group_slug",
                selection=AnalysisQueryRequestSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                query=AnalysisQuerySpec(
                    grain=AnalysisGrain.RUN,
                    filters=[
                        DimensionFilter(
                            key="key",
                            operator=FilterOperator.IN,
                            values=["values"],
                        )
                    ],
                    group_by=["group_by"],
                    measures=[
                        MeasureSpec(
                            source=MeasureSource.METRIC,
                            key="key",
                            aggregate=Aggregate.MEAN,
                        )
                    ],
                    sort=ResultSort.GROUP,
                    sort_measure_index=1,
                    limit=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analysis_query_api_g_group_slug_runs_analysis_query_post(
            group_slug, selection=selection, query=query, request_options=request_options
        )
        return _response.data

    async def list_dashboards_api_g_group_slug_dashboards_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DashboardSummary]:
        """
        List the group's dashboards, most recently updated first.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DashboardSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_dashboards_api_g_group_slug_dashboards_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_dashboards_api_g_group_slug_dashboards_get(
            group_slug, request_options=request_options
        )
        return _response.data

    async def create_dashboard_api_g_group_slug_dashboards_post(
        self,
        group_slug: str,
        *,
        name: str,
        description: str,
        selection: DashboardContentSelection,
        filters: typing.Sequence[DimensionFilter],
        charts: typing.Sequence[ChartSpec],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Save a new dashboard for the group.

        Parameters
        ----------
        group_slug : str

        name : str

        description : str

        selection : DashboardContentSelection

        filters : typing.Sequence[DimensionFilter]

        charts : typing.Sequence[ChartSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQuerySpec,
            AsyncFernApi,
            ChartEncoding,
            ChartKind,
            ChartSpec,
            DashboardContentSelection_Explicit,
            DimensionFilter,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_dashboard_api_g_group_slug_dashboards_post(
                group_slug="group_slug",
                name="name",
                description="description",
                selection=DashboardContentSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                filters=[
                    DimensionFilter(
                        key="key",
                        operator=FilterOperator.IN,
                        values=["values"],
                    )
                ],
                charts=[
                    ChartSpec(
                        chart_id="chart_id",
                        title="title",
                        kind=ChartKind.BAR,
                        query=AnalysisQuerySpec(
                            grain=AnalysisGrain.RUN,
                            filters=[
                                DimensionFilter(
                                    key="key",
                                    operator=FilterOperator.IN,
                                    values=["values"],
                                )
                            ],
                            group_by=["group_by"],
                            measures=[
                                MeasureSpec(
                                    source=MeasureSource.METRIC,
                                    key="key",
                                    aggregate=Aggregate.MEAN,
                                )
                            ],
                            sort=ResultSort.GROUP,
                            sort_measure_index=1,
                            limit=1,
                        ),
                        encoding=ChartEncoding(
                            measure_index=1,
                            y_measure_index=1,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dashboard_api_g_group_slug_dashboards_post(
            group_slug,
            name=name,
            description=description,
            selection=selection,
            filters=filters,
            charts=charts,
            request_options=request_options,
        )
        return _response.data

    async def get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Dashboard:
        """
        Read one of the group's dashboards.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
                group_slug="group_slug",
                dashboard_id="dashboard_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
            group_slug, dashboard_id, request_options=request_options
        )
        return _response.data

    async def update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
        self,
        group_slug: str,
        dashboard_id: str,
        *,
        name: str,
        description: str,
        selection: DashboardContentSelection,
        filters: typing.Sequence[DimensionFilter],
        charts: typing.Sequence[ChartSpec],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Replace a dashboard's name, description, selection, filters, and charts.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

        name : str

        description : str

        selection : DashboardContentSelection

        filters : typing.Sequence[DimensionFilter]

        charts : typing.Sequence[ChartSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            Aggregate,
            AnalysisGrain,
            AnalysisQuerySpec,
            AsyncFernApi,
            ChartEncoding,
            ChartKind,
            ChartSpec,
            DashboardContentSelection_Explicit,
            DimensionFilter,
            FilterOperator,
            MeasureSource,
            MeasureSpec,
            ResultSort,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
                group_slug="group_slug",
                dashboard_id="dashboard_id",
                name="name",
                description="description",
                selection=DashboardContentSelection_Explicit(
                    run_ids=["run_ids"],
                ),
                filters=[
                    DimensionFilter(
                        key="key",
                        operator=FilterOperator.IN,
                        values=["values"],
                    )
                ],
                charts=[
                    ChartSpec(
                        chart_id="chart_id",
                        title="title",
                        kind=ChartKind.BAR,
                        query=AnalysisQuerySpec(
                            grain=AnalysisGrain.RUN,
                            filters=[
                                DimensionFilter(
                                    key="key",
                                    operator=FilterOperator.IN,
                                    values=["values"],
                                )
                            ],
                            group_by=["group_by"],
                            measures=[
                                MeasureSpec(
                                    source=MeasureSource.METRIC,
                                    key="key",
                                    aggregate=Aggregate.MEAN,
                                )
                            ],
                            sort=ResultSort.GROUP,
                            sort_measure_index=1,
                            limit=1,
                        ),
                        encoding=ChartEncoding(
                            measure_index=1,
                            y_measure_index=1,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
            group_slug,
            dashboard_id,
            name=name,
            description=description,
            selection=selection,
            filters=filters,
            charts=charts,
            request_options=request_options,
        )
        return _response.data

    async def delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete one of the group's dashboards.

        Parameters
        ----------
        group_slug : str

        dashboard_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
                group_slug="group_slug",
                dashboard_id="dashboard_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
            group_slug, dashboard_id, request_options=request_options
        )
        return _response.data

    async def list_label_descriptions_api_g_group_slug_labels_descriptions_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LabelDescriptionsResponse:
        """
        List the group's label descriptions, sorted by label.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabelDescriptionsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_label_descriptions_api_g_group_slug_labels_descriptions_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_label_descriptions_api_g_group_slug_labels_descriptions_get(
            group_slug, request_options=request_options
        )
        return _response.data

    async def set_label_description_api_g_group_slug_labels_descriptions_put(
        self, group_slug: str, *, label: str, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LabelDescription:
        """
        Record what a label means, replacing any previous description of it.

        Parameters
        ----------
        group_slug : str

        label : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabelDescription
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.set_label_description_api_g_group_slug_labels_descriptions_put(
                group_slug="group_slug",
                label="label",
                description="description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_label_description_api_g_group_slug_labels_descriptions_put(
            group_slug, label=label, description=description, request_options=request_options
        )
        return _response.data

    async def delete_label_description_api_g_group_slug_labels_descriptions_delete(
        self, group_slug: str, *, label: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a label's description.

        Parameters
        ----------
        group_slug : str

        label : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_label_description_api_g_group_slug_labels_descriptions_delete(
                group_slug="group_slug",
                label="label",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_label_description_api_g_group_slug_labels_descriptions_delete(
            group_slug, label=label, request_options=request_options
        )
        return _response.data

    async def list_scenarios_api_g_group_slug_scenarios_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScenariosResponse:
        """
        List all available scenarios with their knobs files and supported providers.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScenariosResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_scenarios_api_g_group_slug_scenarios_get(
                group_slug="group_slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_scenarios_api_g_group_slug_scenarios_get(
            group_slug, request_options=request_options
        )
        return _response.data

    async def get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
        self, group_slug: str, scenario_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterableKnobsResponse:
        """
        List the scenario's scalar knobs, which are the ones the runs list can filter on.

        Each carries the type its filter control should offer: a number takes the
        ordering operators, a boolean takes true or false, an enum takes one of its
        own values. Knobs holding a list or a mapping are not listed.

        Parameters
        ----------
        group_slug : str

        scenario_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterableKnobsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
                group_slug="group_slug",
                scenario_name="scenario_name",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
                group_slug, scenario_name, request_options=request_options
            )
        )
        return _response.data

    async def get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
        self,
        group_slug: str,
        scenario_name: str,
        knobs_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KnobsContentResponse:
        """
        Return the contents of one of a scenario's knobs presets.

        Parameters
        ----------
        group_slug : str

        scenario_name : str

        knobs_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KnobsContentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
                group_slug="group_slug",
                scenario_name="scenario_name",
                knobs_name="knobs_name",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
                group_slug, scenario_name, knobs_name, request_options=request_options
            )
        )
        return _response.data

    async def whoami_mcp_whoami_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WhoAmIResponse:
        """
        Return the group bound to the calling OAuth access token.

        Lets the CLI learn its ``group_slug`` after the OAuth exchange so it can store it
        in ``~/.glossogen/credentials.json`` and address per-group REST endpoints without
        prompting the user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoAmIResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.whoami_mcp_whoami_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.whoami_mcp_whoami_get(request_options=request_options)
        return _response.data

    async def health_api_health_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthResponse:
        """
        Health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.health_api_health_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_api_health_get(request_options=request_options)
        return _response.data

    async def server_config_api_server_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerConfigResponse:
        """
        Public server feature flags consumed by the frontend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerConfigResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.server_config_api_server_config_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.server_config_api_server_config_get(request_options=request_options)
        return _response.data
