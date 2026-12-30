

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
from ..types.condition import Condition
from ..types.condition_audit import ConditionAudit
from ..types.condition_set import ConditionSet
from ..types.dataset_ref import DatasetRef
from ..types.http_validation_error import HttpValidationError
from ..types.sweep_draft_device import SweepDraftDevice
from ..types.sweep_draft_mode import SweepDraftMode
from ..types.sweep_draft_protocol_id import SweepDraftProtocolId
from ..types.sweep_draft_tasks_item import SweepDraftTasksItem
from ..types.sweep_method import SweepMethod
from ..types.sweep_preview import SweepPreview
from ..types.sweep_record import SweepRecord
from ..types.sweep_report import SweepReport
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSweepsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def sweeps_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SweepRecord]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SweepRecord]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sweeps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SweepRecord],
                    parse_obj_as(
                        type_=typing.List[SweepRecord],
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

    def sweeps_create(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepRecord]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sweeps",
            method="POST",
            json={
                "budgets": budgets,
                "condition_set": convert_and_respect_annotation_metadata(
                    object_=condition_set, annotation=typing.Optional[ConditionSet], direction="write"
                ),
                "dataset": convert_and_respect_annotation_metadata(
                    object_=dataset, annotation=typing.Optional[DatasetRef], direction="write"
                ),
                "device": device,
                "fixed_pa_run_id": fixed_pa_run_id,
                "max_runs": max_runs,
                "max_wall_clock_seconds": max_wall_clock_seconds,
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[SweepMethod], direction="write"
                ),
                "metric_profile_id": metric_profile_id,
                "mode": mode,
                "protocol_id": protocol_id,
                "seeds": seeds,
                "tasks": tasks,
                "title": title,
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
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    def conditions_validate(
        self,
        *,
        conditions: typing.Sequence[Condition],
        device: str,
        dimension: str,
        set_id: str,
        card_sha256: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        held_out_policy: typing.Optional[str] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ConditionAudit]]:
        """
        Parameters
        ----------
        conditions : typing.Sequence[Condition]

        device : str

        dimension : str

        set_id : str

        card_sha256 : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        held_out_policy : typing.Optional[str]

        schema_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ConditionAudit]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sweeps/conditions/validate",
            method="POST",
            json={
                "card_sha256": card_sha256,
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Sequence[Condition], direction="write"
                ),
                "created_at": created_at,
                "device": device,
                "dimension": dimension,
                "held_out_policy": held_out_policy,
                "schema_version": schema_version,
                "set_id": set_id,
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
                    typing.List[ConditionAudit],
                    parse_obj_as(
                        type_=typing.List[ConditionAudit],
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

    def sweep_preview(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SweepPreview]:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepPreview]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sweeps/preview",
            method="POST",
            json={
                "budgets": budgets,
                "condition_set": convert_and_respect_annotation_metadata(
                    object_=condition_set, annotation=typing.Optional[ConditionSet], direction="write"
                ),
                "dataset": convert_and_respect_annotation_metadata(
                    object_=dataset, annotation=typing.Optional[DatasetRef], direction="write"
                ),
                "device": device,
                "fixed_pa_run_id": fixed_pa_run_id,
                "max_runs": max_runs,
                "max_wall_clock_seconds": max_wall_clock_seconds,
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[SweepMethod], direction="write"
                ),
                "metric_profile_id": metric_profile_id,
                "mode": mode,
                "protocol_id": protocol_id,
                "seeds": seeds,
                "tasks": tasks,
                "title": title,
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
                    SweepPreview,
                    parse_obj_as(
                        type_=SweepPreview,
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

    def sweeps_get(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepRecord]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    def sweeps_cancel(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepRecord]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    def sweeps_report(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SweepReport]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepReport]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/report",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepReport,
                    parse_obj_as(
                        type_=SweepReport,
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

    def sweeps_start(
        self,
        sweep_id: str,
        *,
        resume_failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        resume_failed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SweepRecord]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/start",
            method="POST",
            json={
                "resume_failed": resume_failed,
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
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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


class AsyncRawSweepsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def sweeps_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SweepRecord]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SweepRecord]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sweeps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SweepRecord],
                    parse_obj_as(
                        type_=typing.List[SweepRecord],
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

    async def sweeps_create(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepRecord]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sweeps",
            method="POST",
            json={
                "budgets": budgets,
                "condition_set": convert_and_respect_annotation_metadata(
                    object_=condition_set, annotation=typing.Optional[ConditionSet], direction="write"
                ),
                "dataset": convert_and_respect_annotation_metadata(
                    object_=dataset, annotation=typing.Optional[DatasetRef], direction="write"
                ),
                "device": device,
                "fixed_pa_run_id": fixed_pa_run_id,
                "max_runs": max_runs,
                "max_wall_clock_seconds": max_wall_clock_seconds,
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[SweepMethod], direction="write"
                ),
                "metric_profile_id": metric_profile_id,
                "mode": mode,
                "protocol_id": protocol_id,
                "seeds": seeds,
                "tasks": tasks,
                "title": title,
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
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    async def conditions_validate(
        self,
        *,
        conditions: typing.Sequence[Condition],
        device: str,
        dimension: str,
        set_id: str,
        card_sha256: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        held_out_policy: typing.Optional[str] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ConditionAudit]]:
        """
        Parameters
        ----------
        conditions : typing.Sequence[Condition]

        device : str

        dimension : str

        set_id : str

        card_sha256 : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        held_out_policy : typing.Optional[str]

        schema_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ConditionAudit]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sweeps/conditions/validate",
            method="POST",
            json={
                "card_sha256": card_sha256,
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Sequence[Condition], direction="write"
                ),
                "created_at": created_at,
                "device": device,
                "dimension": dimension,
                "held_out_policy": held_out_policy,
                "schema_version": schema_version,
                "set_id": set_id,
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
                    typing.List[ConditionAudit],
                    parse_obj_as(
                        type_=typing.List[ConditionAudit],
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

    async def sweep_preview(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SweepPreview]:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepPreview]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sweeps/preview",
            method="POST",
            json={
                "budgets": budgets,
                "condition_set": convert_and_respect_annotation_metadata(
                    object_=condition_set, annotation=typing.Optional[ConditionSet], direction="write"
                ),
                "dataset": convert_and_respect_annotation_metadata(
                    object_=dataset, annotation=typing.Optional[DatasetRef], direction="write"
                ),
                "device": device,
                "fixed_pa_run_id": fixed_pa_run_id,
                "max_runs": max_runs,
                "max_wall_clock_seconds": max_wall_clock_seconds,
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[SweepMethod], direction="write"
                ),
                "metric_profile_id": metric_profile_id,
                "mode": mode,
                "protocol_id": protocol_id,
                "seeds": seeds,
                "tasks": tasks,
                "title": title,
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
                    SweepPreview,
                    parse_obj_as(
                        type_=SweepPreview,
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

    async def sweeps_get(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepRecord]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    async def sweeps_cancel(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepRecord]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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

    async def sweeps_report(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SweepReport]:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepReport]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/report",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SweepReport,
                    parse_obj_as(
                        type_=SweepReport,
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

    async def sweeps_start(
        self,
        sweep_id: str,
        *,
        resume_failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SweepRecord]:
        """
        Parameters
        ----------
        sweep_id : str

        resume_failed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SweepRecord]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sweeps/{encode_path_param(sweep_id)}/start",
            method="POST",
            json={
                "resume_failed": resume_failed,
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
                    SweepRecord,
                    parse_obj_as(
                        type_=SweepRecord,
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
