

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.comparison_report import ComparisonReport
from ..types.evaluation_result import EvaluationResult
from ..types.figure_panel import FigurePanel
from ..types.figure_spec_mode import FigureSpecMode
from ..types.figure_spec_version import FigureSpecVersion
from ..types.figure_spec_width import FigureSpecWidth
from ..types.http_validation_error import HttpValidationError
from ..types.review_context import ReviewContext
from ..types.rf_conditions import RfConditions
from ..types.rf_conditions_source import RfConditionsSource
from ..types.rf_conditions_version import RfConditionsVersion
from ..types.saved_figure import SavedFigure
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def figures_list(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[SavedFigure]]:
        """
        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SavedFigure]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/figures",
            method="GET",
            params={
                "runs": runs,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SavedFigure],
                    parse_obj_as(
                        type_=typing.List[SavedFigure],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> HttpResponse[SavedFigure]:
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
        HttpResponse[SavedFigure]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/figures",
            method="POST",
            json={
                "mode": mode,
                "panels": convert_and_respect_annotation_metadata(
                    object_=panels, annotation=typing.Sequence[FigurePanel], direction="write"
                ),
                "profiles": profiles,
                "reference_run_id": reference_run_id,
                "title": title,
                "version": version,
                "width": width,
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
                    SavedFigure,
                    parse_obj_as(
                        type_=SavedFigure,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def figures_get(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SavedFigure]:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SavedFigure]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/figures/{encode_path_param(figure_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SavedFigure,
                    parse_obj_as(
                        type_=SavedFigure,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def figures_export(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/figures/{encode_path_param(figure_id)}/export",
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
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> HttpResponse[ComparisonReport]:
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
        HttpResponse[ComparisonReport]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/results/compare",
            method="GET",
            params={
                "runs": runs,
                "profile": profile,
                "reference": reference,
                "mode": mode,
                "profiles": profiles,
                "format": format,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonReport,
                    parse_obj_as(
                        type_=ComparisonReport,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def results_get(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EvaluationResult]:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EvaluationResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}",
            method="GET",
            params={
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvaluationResult,
                    parse_obj_as(
                        type_=EvaluationResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def results_profiles(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Metric profiles under which this run has a stored result (primary first).

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/profiles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def results_report(
        self,
        run_id: str,
        *,
        format: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat] = None,
        language: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/report",
            method="GET",
            params={
                "format": format,
                "language": language,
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
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def result_review(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReviewContext]:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReviewContext]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/review",
            method="GET",
            params={
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReviewContext,
                    parse_obj_as(
                        type_=ReviewContext,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> HttpResponse[RfConditions]:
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
        HttpResponse[RfConditions]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/rf-conditions",
            method="POST",
            json={
                "average_output_power_dbm": average_output_power_dbm,
                "backoff_reference": backoff_reference,
                "bias": bias,
                "calibration_id": calibration_id,
                "carrier_frequency_hz": carrier_frequency_hz,
                "dc_rails_w": dc_rails_w,
                "deembedding": deembedding,
                "dut": dut,
                "fixture": fixture,
                "included_rails": included_rails,
                "input_power_dbm": input_power_dbm,
                "load": load,
                "mode": mode,
                "note": note,
                "pa_dc_power_w": pa_dc_power_w,
                "power_reference_plane": power_reference_plane,
                "recorded_at": recorded_at,
                "reflection_phase_deg": reflection_phase_deg,
                "source": source,
                "supply_v": supply_v,
                "temperature_c": temperature_c,
                "version": version,
                "vswr": vswr,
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
                    RfConditions,
                    parse_obj_as(
                        type_=RfConditions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def figures_list(
        self,
        *,
        runs: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[SavedFigure]]:
        """
        Parameters
        ----------
        runs : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SavedFigure]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/figures",
            method="GET",
            params={
                "runs": runs,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SavedFigure],
                    parse_obj_as(
                        type_=typing.List[SavedFigure],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> AsyncHttpResponse[SavedFigure]:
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
        AsyncHttpResponse[SavedFigure]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/figures",
            method="POST",
            json={
                "mode": mode,
                "panels": convert_and_respect_annotation_metadata(
                    object_=panels, annotation=typing.Sequence[FigurePanel], direction="write"
                ),
                "profiles": profiles,
                "reference_run_id": reference_run_id,
                "title": title,
                "version": version,
                "width": width,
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
                    SavedFigure,
                    parse_obj_as(
                        type_=SavedFigure,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def figures_get(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SavedFigure]:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SavedFigure]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/figures/{encode_path_param(figure_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SavedFigure,
                    parse_obj_as(
                        type_=SavedFigure,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def figures_export(
        self, figure_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        figure_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/figures/{encode_path_param(figure_id)}/export",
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
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> AsyncHttpResponse[ComparisonReport]:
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
        AsyncHttpResponse[ComparisonReport]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/results/compare",
            method="GET",
            params={
                "runs": runs,
                "profile": profile,
                "reference": reference,
                "mode": mode,
                "profiles": profiles,
                "format": format,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonReport,
                    parse_obj_as(
                        type_=ComparisonReport,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def results_get(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EvaluationResult]:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EvaluationResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}",
            method="GET",
            params={
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EvaluationResult,
                    parse_obj_as(
                        type_=EvaluationResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def results_profiles(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Metric profiles under which this run has a stored result (primary first).

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/profiles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def results_report(
        self,
        run_id: str,
        *,
        format: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestFormat] = None,
        language: typing.Optional[ResultsReportApiV1ResultsRunIdReportGetRequestLanguage] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/report",
            method="GET",
            params={
                "format": format,
                "language": language,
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
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def result_review(
        self,
        run_id: str,
        *,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReviewContext]:
        """
        Parameters
        ----------
        run_id : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReviewContext]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/review",
            method="GET",
            params={
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReviewContext,
                    parse_obj_as(
                        type_=ReviewContext,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
    ) -> AsyncHttpResponse[RfConditions]:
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
        AsyncHttpResponse[RfConditions]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/results/{encode_path_param(run_id)}/rf-conditions",
            method="POST",
            json={
                "average_output_power_dbm": average_output_power_dbm,
                "backoff_reference": backoff_reference,
                "bias": bias,
                "calibration_id": calibration_id,
                "carrier_frequency_hz": carrier_frequency_hz,
                "dc_rails_w": dc_rails_w,
                "deembedding": deembedding,
                "dut": dut,
                "fixture": fixture,
                "included_rails": included_rails,
                "input_power_dbm": input_power_dbm,
                "load": load,
                "mode": mode,
                "note": note,
                "pa_dc_power_w": pa_dc_power_w,
                "power_reference_plane": power_reference_plane,
                "recorded_at": recorded_at,
                "reflection_phase_deg": reflection_phase_deg,
                "source": source,
                "supply_v": supply_v,
                "temperature_c": temperature_c,
                "version": version,
                "vswr": vswr,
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
                    RfConditions,
                    parse_obj_as(
                        type_=RfConditions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
