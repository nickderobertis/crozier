

import typing
from json.decoder import JSONDecodeError

from . import core
from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.unprocessable_entity_error import UnprocessableEntityError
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[RunListResponse]:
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
        HttpResponse[RunListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs",
            method="GET",
            params={
                "scenario": scenario,
                "contains_agent_id": contains_agent_id,
                "status": status,
                "labels": labels,
                "run_id_contains": run_id_contains,
                "knob": knob,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunListResponse,
                    parse_obj_as(
                        type_=RunListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_branches_api_g_group_slug_branches_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BranchListResponse]:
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
        HttpResponse[BranchListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/branches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BranchListResponse,
                    parse_obj_as(
                        type_=BranchListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunDetailResponse]:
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
        HttpResponse[RunDetailResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunDetailResponse,
                    parse_obj_as(
                        type_=RunDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ThreadExport]:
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
        HttpResponse[ThreadExport]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/agents/{encode_path_param(agent_id)}/thread",
            method="GET",
            params={
                "round": round,
                "format": format,
                "include_thinking": include_thinking,
                "flatten_tools": flatten_tools,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadExport,
                    parse_obj_as(
                        type_=ThreadExport,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[EvalReportResponse]]:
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
        HttpResponse[typing.Optional[EvalReportResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluation",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[EvalReportResponse],
                    parse_obj_as(
                        type_=typing.Optional[EvalReportResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[UpdateEvaluationResponse]:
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
        HttpResponse[UpdateEvaluationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluation",
            method="PUT",
            json={
                "simulation_id": simulation_id,
                "scenario_name": scenario_name,
                "measurements": convert_and_respect_annotation_metadata(
                    object_=measurements, annotation=typing.Sequence[Measurement], direction="write"
                ),
                "evaluation_cost": convert_and_respect_annotation_metadata(
                    object_=evaluation_cost, annotation=EvaluationCost, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateEvaluationResponse,
                    parse_obj_as(
                        type_=UpdateEvaluationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EvalLogsResponse]:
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
        HttpResponse[EvalLogsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/eval-logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvalLogsResponse,
                    parse_obj_as(
                        type_=EvalLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DebugLogsResponse]:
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
        HttpResponse[DebugLogsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/debug-logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DebugLogsResponse,
                    parse_obj_as(
                        type_=DebugLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/stop",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[StartEvaluationResponse]:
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
        HttpResponse[StartEvaluationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluate",
            method="POST",
            json={
                "model": model,
                "provider": provider,
                "metrics": metrics,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StartEvaluationResponse,
                    parse_obj_as(
                        type_=StartEvaluationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse]:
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
        HttpResponse[StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse]
            SSE event stream. Each SSE frame has an `event` field matching the event_type discriminator and a `data` field containing the JSON payload.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse,
                    parse_obj_as(
                        type_=StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateLabelsResponse]:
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
        HttpResponse[UpdateLabelsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/labels",
            method="PUT",
            json={
                "labels": labels,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateLabelsResponse,
                    parse_obj_as(
                        type_=UpdateLabelsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NoteResponse]:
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
        HttpResponse[NoteResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/note",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NoteResponse,
                    parse_obj_as(
                        type_=NoteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateNoteResponse]:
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
        HttpResponse[UpdateNoteResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/note",
            method="PUT",
            json={
                "content": content,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateNoteResponse,
                    parse_obj_as(
                        type_=UpdateNoteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_all_labels_api_g_group_slug_labels_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AllLabelsResponse]:
        """
        Get all unique labels across the active group's simulation runs.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AllLabelsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AllLabelsResponse,
                    parse_obj_as(
                        type_=AllLabelsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        channel_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            PDF document of the simulation run.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/pdf",
            method="GET",
            params={
                "channel_id": channel_id,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Tar.gz bundle of the simulation run.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/bundle",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Zip archive of the simulation run, nested under a run-id folder.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/zip",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def import_run_bundle_api_g_group_slug_runs_import_post(
        self, group_slug: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ImportBundleResponse]:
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
        HttpResponse[ImportBundleResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/import",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImportBundleResponse,
                    parse_obj_as(
                        type_=ImportBundleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
        self,
        group_slug: str,
        *,
        selection: ExportPreviewRequestSelection,
        include_raw_size_estimate: bool,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MultiRunExportPreview]:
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
        HttpResponse[MultiRunExportPreview]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/preview",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=ExportPreviewRequestSelection, direction="write"
                ),
                "include_raw_size_estimate": include_raw_size_estimate,
                "include_logs": include_logs,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MultiRunExportPreview,
                    parse_obj_as(
                        type_=MultiRunExportPreview,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_runs_raw_api_g_group_slug_runs_export_raw_post(
        self,
        group_slug: str,
        *,
        selection: RawExportRequestSelection,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Zip of the selected run folders, nested per scenario and run.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/raw",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=RawExportRequestSelection, direction="write"
                ),
                "include_logs": include_logs,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            One CSV when a single table was asked for, otherwise a zip of them.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/csv",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=CsvExportRequestSelection, direction="write"
                ),
                "frames": frames,
                "columns": columns,
                "metrics": metrics,
                "repeat_run_columns": repeat_run_columns,
                "include_metric_summaries": include_metric_summaries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def analysis_fields_api_g_group_slug_runs_analysis_fields_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisFieldsRequestSelection,
        grain: AnalysisGrain,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisFieldCatalog]:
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
        HttpResponse[AnalysisFieldCatalog]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/analysis/fields",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=AnalysisFieldsRequestSelection, direction="write"
                ),
                "grain": grain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnalysisFieldCatalog,
                    parse_obj_as(
                        type_=AnalysisFieldCatalog,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def analysis_query_api_g_group_slug_runs_analysis_query_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisQueryRequestSelection,
        query: AnalysisQuerySpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisResult]:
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
        HttpResponse[AnalysisResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/analysis/query",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=AnalysisQueryRequestSelection, direction="write"
                ),
                "query": convert_and_respect_annotation_metadata(
                    object_=query, annotation=AnalysisQuerySpec, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnalysisResult,
                    parse_obj_as(
                        type_=AnalysisResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_dashboards_api_g_group_slug_dashboards_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[DashboardSummary]]:
        """
        List the group's dashboards, most recently updated first.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DashboardSummary]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DashboardSummary],
                    parse_obj_as(
                        type_=typing.List[DashboardSummary],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[Dashboard]:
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
        HttpResponse[Dashboard]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards",
            method="POST",
            json={
                "name": name,
                "description": description,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=DashboardContentSelection, direction="write"
                ),
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=typing.Sequence[DimensionFilter], direction="write"
                ),
                "charts": convert_and_respect_annotation_metadata(
                    object_=charts, annotation=typing.Sequence[ChartSpec], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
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
        HttpResponse[Dashboard]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[Dashboard]:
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
        HttpResponse[Dashboard]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=DashboardContentSelection, direction="write"
                ),
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=typing.Sequence[DimensionFilter], direction="write"
                ),
                "charts": convert_and_respect_annotation_metadata(
                    object_=charts, annotation=typing.Sequence[ChartSpec], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_label_descriptions_api_g_group_slug_labels_descriptions_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LabelDescriptionsResponse]:
        """
        List the group's label descriptions, sorted by label.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LabelDescriptionsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabelDescriptionsResponse,
                    parse_obj_as(
                        type_=LabelDescriptionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_label_description_api_g_group_slug_labels_descriptions_put(
        self, group_slug: str, *, label: str, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LabelDescription]:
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
        HttpResponse[LabelDescription]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="PUT",
            json={
                "label": label,
                "description": description,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabelDescription,
                    parse_obj_as(
                        type_=LabelDescription,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_label_description_api_g_group_slug_labels_descriptions_delete(
        self, group_slug: str, *, label: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="DELETE",
            params={
                "label": label,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_scenarios_api_g_group_slug_scenarios_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ScenariosResponse]:
        """
        List all available scenarios with their knobs files and supported providers.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScenariosResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScenariosResponse,
                    parse_obj_as(
                        type_=ScenariosResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
        self, group_slug: str, scenario_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FilterableKnobsResponse]:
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
        HttpResponse[FilterableKnobsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios/{encode_path_param(scenario_name)}/filterable-knobs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FilterableKnobsResponse,
                    parse_obj_as(
                        type_=FilterableKnobsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
        self,
        group_slug: str,
        scenario_name: str,
        knobs_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[KnobsContentResponse]:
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
        HttpResponse[KnobsContentResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios/{encode_path_param(scenario_name)}/knobs/{encode_path_param(knobs_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KnobsContentResponse,
                    parse_obj_as(
                        type_=KnobsContentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def whoami_mcp_whoami_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WhoAmIResponse]:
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
        HttpResponse[WhoAmIResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "mcp/whoami",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoAmIResponse,
                    parse_obj_as(
                        type_=WhoAmIResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def health_api_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HealthResponse]:
        """
        Health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HealthResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthResponse,
                    parse_obj_as(
                        type_=HealthResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def server_config_api_server_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerConfigResponse]:
        """
        Public server feature flags consumed by the frontend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerConfigResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/server-config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerConfigResponse,
                    parse_obj_as(
                        type_=ServerConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[RunListResponse]:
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
        AsyncHttpResponse[RunListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs",
            method="GET",
            params={
                "scenario": scenario,
                "contains_agent_id": contains_agent_id,
                "status": status,
                "labels": labels,
                "run_id_contains": run_id_contains,
                "knob": knob,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunListResponse,
                    parse_obj_as(
                        type_=RunListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_branches_api_g_group_slug_branches_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BranchListResponse]:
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
        AsyncHttpResponse[BranchListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/branches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BranchListResponse,
                    parse_obj_as(
                        type_=BranchListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunDetailResponse]:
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
        AsyncHttpResponse[RunDetailResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunDetailResponse,
                    parse_obj_as(
                        type_=RunDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ThreadExport]:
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
        AsyncHttpResponse[ThreadExport]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/agents/{encode_path_param(agent_id)}/thread",
            method="GET",
            params={
                "round": round,
                "format": format,
                "include_thinking": include_thinking,
                "flatten_tools": flatten_tools,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadExport,
                    parse_obj_as(
                        type_=ThreadExport,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[EvalReportResponse]]:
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
        AsyncHttpResponse[typing.Optional[EvalReportResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluation",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[EvalReportResponse],
                    parse_obj_as(
                        type_=typing.Optional[EvalReportResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[UpdateEvaluationResponse]:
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
        AsyncHttpResponse[UpdateEvaluationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluation",
            method="PUT",
            json={
                "simulation_id": simulation_id,
                "scenario_name": scenario_name,
                "measurements": convert_and_respect_annotation_metadata(
                    object_=measurements, annotation=typing.Sequence[Measurement], direction="write"
                ),
                "evaluation_cost": convert_and_respect_annotation_metadata(
                    object_=evaluation_cost, annotation=EvaluationCost, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateEvaluationResponse,
                    parse_obj_as(
                        type_=UpdateEvaluationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EvalLogsResponse]:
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
        AsyncHttpResponse[EvalLogsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/eval-logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvalLogsResponse,
                    parse_obj_as(
                        type_=EvalLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DebugLogsResponse]:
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
        AsyncHttpResponse[DebugLogsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/debug-logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DebugLogsResponse,
                    parse_obj_as(
                        type_=DebugLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/stop",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[StartEvaluationResponse]:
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
        AsyncHttpResponse[StartEvaluationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/evaluate",
            method="POST",
            json={
                "model": model,
                "provider": provider,
                "metrics": metrics,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StartEvaluationResponse,
                    parse_obj_as(
                        type_=StartEvaluationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse]:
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
        AsyncHttpResponse[StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse]
            SSE event stream. Each SSE frame has an `event` field matching the event_type discriminator and a `data` field containing the JSON payload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse,
                    parse_obj_as(
                        type_=StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateLabelsResponse]:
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
        AsyncHttpResponse[UpdateLabelsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/labels",
            method="PUT",
            json={
                "labels": labels,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateLabelsResponse,
                    parse_obj_as(
                        type_=UpdateLabelsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NoteResponse]:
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
        AsyncHttpResponse[NoteResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/note",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NoteResponse,
                    parse_obj_as(
                        type_=NoteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateNoteResponse]:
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
        AsyncHttpResponse[UpdateNoteResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/note",
            method="PUT",
            json={
                "content": content,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateNoteResponse,
                    parse_obj_as(
                        type_=UpdateNoteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_all_labels_api_g_group_slug_labels_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AllLabelsResponse]:
        """
        Get all unique labels across the active group's simulation runs.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AllLabelsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AllLabelsResponse,
                    parse_obj_as(
                        type_=AllLabelsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        channel_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            PDF document of the simulation run.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/pdf",
            method="GET",
            params={
                "channel_id": channel_id,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Tar.gz bundle of the simulation run.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/bundle",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
        self,
        group_slug: str,
        scenario: str,
        run_dir_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Zip archive of the simulation run, nested under a run-id folder.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/{encode_path_param(scenario)}/{encode_path_param(run_dir_name)}/export/zip",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def import_run_bundle_api_g_group_slug_runs_import_post(
        self, group_slug: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ImportBundleResponse]:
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
        AsyncHttpResponse[ImportBundleResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/import",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImportBundleResponse,
                    parse_obj_as(
                        type_=ImportBundleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
        self,
        group_slug: str,
        *,
        selection: ExportPreviewRequestSelection,
        include_raw_size_estimate: bool,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MultiRunExportPreview]:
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
        AsyncHttpResponse[MultiRunExportPreview]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/preview",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=ExportPreviewRequestSelection, direction="write"
                ),
                "include_raw_size_estimate": include_raw_size_estimate,
                "include_logs": include_logs,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MultiRunExportPreview,
                    parse_obj_as(
                        type_=MultiRunExportPreview,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_runs_raw_api_g_group_slug_runs_export_raw_post(
        self,
        group_slug: str,
        *,
        selection: RawExportRequestSelection,
        include_logs: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Zip of the selected run folders, nested per scenario and run.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/raw",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=RawExportRequestSelection, direction="write"
                ),
                "include_logs": include_logs,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            One CSV when a single table was asked for, otherwise a zip of them.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/export/csv",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=CsvExportRequestSelection, direction="write"
                ),
                "frames": frames,
                "columns": columns,
                "metrics": metrics,
                "repeat_run_columns": repeat_run_columns,
                "include_metric_summaries": include_metric_summaries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def analysis_fields_api_g_group_slug_runs_analysis_fields_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisFieldsRequestSelection,
        grain: AnalysisGrain,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AnalysisFieldCatalog]:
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
        AsyncHttpResponse[AnalysisFieldCatalog]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/analysis/fields",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=AnalysisFieldsRequestSelection, direction="write"
                ),
                "grain": grain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnalysisFieldCatalog,
                    parse_obj_as(
                        type_=AnalysisFieldCatalog,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def analysis_query_api_g_group_slug_runs_analysis_query_post(
        self,
        group_slug: str,
        *,
        selection: AnalysisQueryRequestSelection,
        query: AnalysisQuerySpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AnalysisResult]:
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
        AsyncHttpResponse[AnalysisResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/runs/analysis/query",
            method="POST",
            json={
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=AnalysisQueryRequestSelection, direction="write"
                ),
                "query": convert_and_respect_annotation_metadata(
                    object_=query, annotation=AnalysisQuerySpec, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnalysisResult,
                    parse_obj_as(
                        type_=AnalysisResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_dashboards_api_g_group_slug_dashboards_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[DashboardSummary]]:
        """
        List the group's dashboards, most recently updated first.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DashboardSummary]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DashboardSummary],
                    parse_obj_as(
                        type_=typing.List[DashboardSummary],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[Dashboard]:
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
        AsyncHttpResponse[Dashboard]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards",
            method="POST",
            json={
                "name": name,
                "description": description,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=DashboardContentSelection, direction="write"
                ),
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=typing.Sequence[DimensionFilter], direction="write"
                ),
                "charts": convert_and_respect_annotation_metadata(
                    object_=charts, annotation=typing.Sequence[ChartSpec], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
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
        AsyncHttpResponse[Dashboard]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[Dashboard]:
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
        AsyncHttpResponse[Dashboard]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=DashboardContentSelection, direction="write"
                ),
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=typing.Sequence[DimensionFilter], direction="write"
                ),
                "charts": convert_and_respect_annotation_metadata(
                    object_=charts, annotation=typing.Sequence[ChartSpec], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
        self, group_slug: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/dashboards/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_label_descriptions_api_g_group_slug_labels_descriptions_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LabelDescriptionsResponse]:
        """
        List the group's label descriptions, sorted by label.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LabelDescriptionsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabelDescriptionsResponse,
                    parse_obj_as(
                        type_=LabelDescriptionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_label_description_api_g_group_slug_labels_descriptions_put(
        self, group_slug: str, *, label: str, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LabelDescription]:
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
        AsyncHttpResponse[LabelDescription]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="PUT",
            json={
                "label": label,
                "description": description,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabelDescription,
                    parse_obj_as(
                        type_=LabelDescription,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_label_description_api_g_group_slug_labels_descriptions_delete(
        self, group_slug: str, *, label: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/labels/descriptions",
            method="DELETE",
            params={
                "label": label,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_scenarios_api_g_group_slug_scenarios_get(
        self, group_slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ScenariosResponse]:
        """
        List all available scenarios with their knobs files and supported providers.

        Parameters
        ----------
        group_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScenariosResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScenariosResponse,
                    parse_obj_as(
                        type_=ScenariosResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
        self, group_slug: str, scenario_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FilterableKnobsResponse]:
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
        AsyncHttpResponse[FilterableKnobsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios/{encode_path_param(scenario_name)}/filterable-knobs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FilterableKnobsResponse,
                    parse_obj_as(
                        type_=FilterableKnobsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
        self,
        group_slug: str,
        scenario_name: str,
        knobs_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[KnobsContentResponse]:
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
        AsyncHttpResponse[KnobsContentResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/g/{encode_path_param(group_slug)}/scenarios/{encode_path_param(scenario_name)}/knobs/{encode_path_param(knobs_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KnobsContentResponse,
                    parse_obj_as(
                        type_=KnobsContentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def whoami_mcp_whoami_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WhoAmIResponse]:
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
        AsyncHttpResponse[WhoAmIResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "mcp/whoami",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoAmIResponse,
                    parse_obj_as(
                        type_=WhoAmIResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def health_api_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HealthResponse]:
        """
        Health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HealthResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthResponse,
                    parse_obj_as(
                        type_=HealthResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def server_config_api_server_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerConfigResponse]:
        """
        Public server feature flags consumed by the frontend.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerConfigResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/server-config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerConfigResponse,
                    parse_obj_as(
                        type_=ServerConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
