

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
from ..types.calibration_record import CalibrationRecord
from ..types.http_validation_error import HttpValidationError
from ..types.instrument_record import InstrumentRecord
from ..types.measurement_session import MeasurementSession
from ..types.measurement_session_spec_interval import MeasurementSessionSpecInterval
from ..types.measurement_session_spec_source import MeasurementSessionSpecSource
from ..types.measurement_session_spec_version import MeasurementSessionSpecVersion
from ..types.rf_conditions import RfConditions
from ..types.session_capture import SessionCapture
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMeasurementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def measurement_sessions_list(
        self, *, run_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[MeasurementSession]]:
        """
        Parameters
        ----------
        run_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MeasurementSession]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/measurement-sessions",
            method="GET",
            params={
                "run_id": run_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MeasurementSession],
                    parse_obj_as(
                        type_=typing.List[MeasurementSession],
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

    def measurement_sessions_create(
        self,
        *,
        captures: typing.Sequence[SessionCapture],
        dut: str,
        profile_id: str,
        title: str,
        calibrations: typing.Optional[typing.Sequence[CalibrationRecord]] = OMIT,
        conditions: typing.Optional[RfConditions] = OMIT,
        instruments: typing.Optional[typing.Sequence[InstrumentRecord]] = OMIT,
        interval: typing.Optional[MeasurementSessionSpecInterval] = OMIT,
        notes: typing.Optional[str] = OMIT,
        operator: typing.Optional[str] = OMIT,
        power_tolerance_db: typing.Optional[float] = OMIT,
        reference_plane: typing.Optional[str] = OMIT,
        source: typing.Optional[MeasurementSessionSpecSource] = OMIT,
        uncertainty_budget: typing.Optional[str] = OMIT,
        version: typing.Optional[MeasurementSessionSpecVersion] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MeasurementSession]:
        """
        Parameters
        ----------
        captures : typing.Sequence[SessionCapture]

        dut : str

        profile_id : str

        title : str

        calibrations : typing.Optional[typing.Sequence[CalibrationRecord]]

        conditions : typing.Optional[RfConditions]

        instruments : typing.Optional[typing.Sequence[InstrumentRecord]]

        interval : typing.Optional[MeasurementSessionSpecInterval]

        notes : typing.Optional[str]

        operator : typing.Optional[str]

        power_tolerance_db : typing.Optional[float]

        reference_plane : typing.Optional[str]

        source : typing.Optional[MeasurementSessionSpecSource]

        uncertainty_budget : typing.Optional[str]

        version : typing.Optional[MeasurementSessionSpecVersion]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasurementSession]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/measurement-sessions",
            method="POST",
            json={
                "calibrations": convert_and_respect_annotation_metadata(
                    object_=calibrations, annotation=typing.Sequence[CalibrationRecord], direction="write"
                ),
                "captures": convert_and_respect_annotation_metadata(
                    object_=captures, annotation=typing.Sequence[SessionCapture], direction="write"
                ),
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Optional[RfConditions], direction="write"
                ),
                "dut": dut,
                "instruments": convert_and_respect_annotation_metadata(
                    object_=instruments, annotation=typing.Sequence[InstrumentRecord], direction="write"
                ),
                "interval": interval,
                "notes": notes,
                "operator": operator,
                "power_tolerance_db": power_tolerance_db,
                "profile_id": profile_id,
                "reference_plane": reference_plane,
                "source": source,
                "title": title,
                "uncertainty_budget": uncertainty_budget,
                "version": version,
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
                    MeasurementSession,
                    parse_obj_as(
                        type_=MeasurementSession,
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

    def measurement_session_get(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MeasurementSession]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasurementSession]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/measurement-sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasurementSession,
                    parse_obj_as(
                        type_=MeasurementSession,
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


class AsyncRawMeasurementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def measurement_sessions_list(
        self, *, run_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[MeasurementSession]]:
        """
        Parameters
        ----------
        run_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MeasurementSession]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/measurement-sessions",
            method="GET",
            params={
                "run_id": run_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MeasurementSession],
                    parse_obj_as(
                        type_=typing.List[MeasurementSession],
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

    async def measurement_sessions_create(
        self,
        *,
        captures: typing.Sequence[SessionCapture],
        dut: str,
        profile_id: str,
        title: str,
        calibrations: typing.Optional[typing.Sequence[CalibrationRecord]] = OMIT,
        conditions: typing.Optional[RfConditions] = OMIT,
        instruments: typing.Optional[typing.Sequence[InstrumentRecord]] = OMIT,
        interval: typing.Optional[MeasurementSessionSpecInterval] = OMIT,
        notes: typing.Optional[str] = OMIT,
        operator: typing.Optional[str] = OMIT,
        power_tolerance_db: typing.Optional[float] = OMIT,
        reference_plane: typing.Optional[str] = OMIT,
        source: typing.Optional[MeasurementSessionSpecSource] = OMIT,
        uncertainty_budget: typing.Optional[str] = OMIT,
        version: typing.Optional[MeasurementSessionSpecVersion] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MeasurementSession]:
        """
        Parameters
        ----------
        captures : typing.Sequence[SessionCapture]

        dut : str

        profile_id : str

        title : str

        calibrations : typing.Optional[typing.Sequence[CalibrationRecord]]

        conditions : typing.Optional[RfConditions]

        instruments : typing.Optional[typing.Sequence[InstrumentRecord]]

        interval : typing.Optional[MeasurementSessionSpecInterval]

        notes : typing.Optional[str]

        operator : typing.Optional[str]

        power_tolerance_db : typing.Optional[float]

        reference_plane : typing.Optional[str]

        source : typing.Optional[MeasurementSessionSpecSource]

        uncertainty_budget : typing.Optional[str]

        version : typing.Optional[MeasurementSessionSpecVersion]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasurementSession]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/measurement-sessions",
            method="POST",
            json={
                "calibrations": convert_and_respect_annotation_metadata(
                    object_=calibrations, annotation=typing.Sequence[CalibrationRecord], direction="write"
                ),
                "captures": convert_and_respect_annotation_metadata(
                    object_=captures, annotation=typing.Sequence[SessionCapture], direction="write"
                ),
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Optional[RfConditions], direction="write"
                ),
                "dut": dut,
                "instruments": convert_and_respect_annotation_metadata(
                    object_=instruments, annotation=typing.Sequence[InstrumentRecord], direction="write"
                ),
                "interval": interval,
                "notes": notes,
                "operator": operator,
                "power_tolerance_db": power_tolerance_db,
                "profile_id": profile_id,
                "reference_plane": reference_plane,
                "source": source,
                "title": title,
                "uncertainty_budget": uncertainty_budget,
                "version": version,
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
                    MeasurementSession,
                    parse_obj_as(
                        type_=MeasurementSession,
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

    async def measurement_session_get(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MeasurementSession]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasurementSession]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/measurement-sessions/{encode_path_param(session_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasurementSession,
                    parse_obj_as(
                        type_=MeasurementSession,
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
