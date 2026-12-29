

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.cost_attachment import CostAttachment
from ..types.cost_values import CostValues
from ..types.hardware_cost_entry import HardwareCostEntry
from ..types.hardware_cost_report import HardwareCostReport
from ..types.http_validation_error import HttpValidationError
from ..types.precision_module import PrecisionModule
from .types.hardware_cost_draft_source_kind import HardwareCostDraftSourceKind
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawHardwareCostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def costs(
        self,
        *,
        runs: str,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HardwareCostReport]:
        """
        Parameters
        ----------
        runs : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HardwareCostReport]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/hardware/costs",
            method="GET",
            params={
                "runs": runs,
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HardwareCostReport,
                    parse_obj_as(
                        type_=HardwareCostReport,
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

    def record(
        self,
        *,
        activity: str,
        batch_size: int,
        boundary: str,
        precision: typing.Sequence[PrecisionModule],
        profile_id: str,
        report_sha256: str,
        run_id: str,
        source_kind: HardwareCostDraftSourceKind,
        target: str,
        title: str,
        values: CostValues,
        clock_hz: typing.Optional[float] = OMIT,
        notes: typing.Optional[str] = OMIT,
        process: typing.Optional[str] = OMIT,
        synthetic: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HardwareCostEntry]:
        """
        Parameters
        ----------
        activity : str

        batch_size : int

        boundary : str

        precision : typing.Sequence[PrecisionModule]

        profile_id : str

        report_sha256 : str

        run_id : str

        source_kind : HardwareCostDraftSourceKind

        target : str

        title : str

        values : CostValues

        clock_hz : typing.Optional[float]

        notes : typing.Optional[str]

        process : typing.Optional[str]

        synthetic : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HardwareCostEntry]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/hardware/costs",
            method="POST",
            json={
                "activity": activity,
                "batch_size": batch_size,
                "boundary": boundary,
                "clock_hz": clock_hz,
                "notes": notes,
                "precision": convert_and_respect_annotation_metadata(
                    object_=precision, annotation=typing.Sequence[PrecisionModule], direction="write"
                ),
                "process": process,
                "profile_id": profile_id,
                "report_sha256": report_sha256,
                "run_id": run_id,
                "source_kind": source_kind,
                "synthetic": synthetic,
                "target": target,
                "title": title,
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=CostValues, direction="write"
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
                    HardwareCostEntry,
                    parse_obj_as(
                        type_=HardwareCostEntry,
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

    def upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CostAttachment]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CostAttachment]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/hardware/reports/upload",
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
                    CostAttachment,
                    parse_obj_as(
                        type_=CostAttachment,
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

    def download(
        self, digest: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        digest : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/hardware/reports/{encode_path_param(digest)}/download",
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


class AsyncRawHardwareCostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def costs(
        self,
        *,
        runs: str,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HardwareCostReport]:
        """
        Parameters
        ----------
        runs : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HardwareCostReport]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/hardware/costs",
            method="GET",
            params={
                "runs": runs,
                "profile": profile,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HardwareCostReport,
                    parse_obj_as(
                        type_=HardwareCostReport,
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

    async def record(
        self,
        *,
        activity: str,
        batch_size: int,
        boundary: str,
        precision: typing.Sequence[PrecisionModule],
        profile_id: str,
        report_sha256: str,
        run_id: str,
        source_kind: HardwareCostDraftSourceKind,
        target: str,
        title: str,
        values: CostValues,
        clock_hz: typing.Optional[float] = OMIT,
        notes: typing.Optional[str] = OMIT,
        process: typing.Optional[str] = OMIT,
        synthetic: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HardwareCostEntry]:
        """
        Parameters
        ----------
        activity : str

        batch_size : int

        boundary : str

        precision : typing.Sequence[PrecisionModule]

        profile_id : str

        report_sha256 : str

        run_id : str

        source_kind : HardwareCostDraftSourceKind

        target : str

        title : str

        values : CostValues

        clock_hz : typing.Optional[float]

        notes : typing.Optional[str]

        process : typing.Optional[str]

        synthetic : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HardwareCostEntry]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/hardware/costs",
            method="POST",
            json={
                "activity": activity,
                "batch_size": batch_size,
                "boundary": boundary,
                "clock_hz": clock_hz,
                "notes": notes,
                "precision": convert_and_respect_annotation_metadata(
                    object_=precision, annotation=typing.Sequence[PrecisionModule], direction="write"
                ),
                "process": process,
                "profile_id": profile_id,
                "report_sha256": report_sha256,
                "run_id": run_id,
                "source_kind": source_kind,
                "synthetic": synthetic,
                "target": target,
                "title": title,
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=CostValues, direction="write"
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
                    HardwareCostEntry,
                    parse_obj_as(
                        type_=HardwareCostEntry,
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

    async def upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CostAttachment]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CostAttachment]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/hardware/reports/upload",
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
                    CostAttachment,
                    parse_obj_as(
                        type_=CostAttachment,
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

    async def download(
        self, digest: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        digest : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/hardware/reports/{encode_path_param(digest)}/download",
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
