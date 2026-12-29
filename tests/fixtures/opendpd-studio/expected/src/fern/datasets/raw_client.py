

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
from ..types.builtin_dataset_info import BuiltinDatasetInfo
from ..types.csv_inspection import CsvInspection
from ..types.csv_options import CsvOptions
from ..types.dataset_analysis import DatasetAnalysis
from ..types.dataset_import_defaults import DatasetImportDefaults
from ..types.dataset_manifest import DatasetManifest
from ..types.dataset_origin import DatasetOrigin
from ..types.dataset_version import DatasetVersion
from ..types.diagnostic_report import DiagnosticReport
from ..types.file_entry_info import FileEntryInfo
from ..types.http_validation_error import HttpValidationError
from ..types.import_root_info import ImportRootInfo
from ..types.preprocess_preview import PreprocessPreview
from ..types.preprocessing_params import PreprocessingParams
from ..types.signal_spec import SignalSpec
from ..types.source_info_out import SourceInfoOut
from ..types.source_ref import SourceRef
from ..types.upload_result import UploadResult
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDatasetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def datasets_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[DatasetManifest]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DatasetManifest]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DatasetManifest],
                    parse_obj_as(
                        type_=typing.List[DatasetManifest],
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

    def datasets_builtin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BuiltinDatasetInfo]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BuiltinDatasetInfo]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/builtin",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BuiltinDatasetInfo],
                    parse_obj_as(
                        type_=typing.List[BuiltinDatasetInfo],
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

    def dataset_csv_create(
        self,
        *,
        dataset_id: str,
        display_name: str,
        expected_sha256: str,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : str

        expected_sha256 : str

        source : SourceRef

        options : typing.Optional[CsvOptions]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetManifest]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/csv",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "display_name": display_name,
                "expected_sha256": expected_sha256,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CsvOptions, direction="write"
                ),
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
                ),
                "split": convert_and_respect_annotation_metadata(
                    object_=split, annotation=DatasetImportDefaults, direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    def dataset_csv_preview(
        self,
        *,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CsvInspection]:
        """
        Parameters
        ----------
        source : SourceRef

        options : typing.Optional[CsvOptions]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CsvInspection]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/csv/preview",
            method="POST",
            json={
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CsvOptions, direction="write"
                ),
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
                ),
                "split": convert_and_respect_annotation_metadata(
                    object_=split, annotation=DatasetImportDefaults, direction="write"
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
                    CsvInspection,
                    parse_obj_as(
                        type_=CsvInspection,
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

    def dataset_import(
        self,
        *,
        source: SourceRef,
        dataset_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        mapping: typing.Optional[typing.Dict[str, str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        source : SourceRef

        dataset_id : typing.Optional[str]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        mapping : typing.Optional[typing.Dict[str, str]]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetManifest]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "display_name": display_name,
                "guard_samples": guard_samples,
                "mapping": mapping,
                "notes": notes,
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    def dataset_import_builtin(
        self,
        *,
        name: str,
        dataset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        name : str

        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetManifest]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-builtin",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "name": name,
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    def dataset_import_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DatasetImportDefaults]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetImportDefaults]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-defaults",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetImportDefaults,
                    parse_obj_as(
                        type_=DatasetImportDefaults,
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

    def import_roots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ImportRootInfo]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ImportRootInfo]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-roots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ImportRootInfo],
                    parse_obj_as(
                        type_=typing.List[ImportRootInfo],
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

    def import_root_files(
        self,
        root_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[FileEntryInfo]]:
        """
        Parameters
        ----------
        root_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FileEntryInfo]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/import-roots/{encode_path_param(root_id)}/files",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileEntryInfo],
                    parse_obj_as(
                        type_=typing.List[FileEntryInfo],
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

    def dataset_inspect(
        self, *, path: str, root_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SourceInfoOut]:
        """
        Parameters
        ----------
        path : str

        root_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SourceInfoOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/inspect",
            method="POST",
            json={
                "path": path,
                "root_id": root_id,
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
                    SourceInfoOut,
                    parse_obj_as(
                        type_=SourceInfoOut,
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

    def dataset_upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UploadResult]:
        """
        Validate the entire CSV in quarantine before publishing an import reference.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/datasets/upload",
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
                    UploadResult,
                    parse_obj_as(
                        type_=UploadResult,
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

    def dataset_get(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetManifest]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    def dataset_analysis(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetAnalysis]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetAnalysis]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/analysis",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetAnalysis,
                    parse_obj_as(
                        type_=DatasetAnalysis,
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

    def dataset_diagnostics_latest(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[DiagnosticReport]]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[DiagnosticReport]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[DiagnosticReport],
                    parse_obj_as(
                        type_=typing.Optional[DiagnosticReport],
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

    def dataset_diagnostics_run(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DiagnosticReport]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiagnosticReport]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/diagnostics",
            method="POST",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiagnosticReport,
                    parse_obj_as(
                        type_=DiagnosticReport,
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

    def dataset_update(
        self,
        dataset_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : typing.Optional[str]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetManifest]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/manifest",
            method="POST",
            json={
                "display_name": display_name,
                "notes": notes,
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=typing.Optional[SignalSpec], direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    def dataset_preprocess(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetVersion]:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetVersion]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/preprocess",
            method="POST",
            json={
                "base_version": base_version,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PreprocessingParams, direction="write"
                ),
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
                    DatasetVersion,
                    parse_obj_as(
                        type_=DatasetVersion,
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

    def dataset_preprocess_preview(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PreprocessPreview]:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PreprocessPreview]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/preprocess/preview",
            method="POST",
            json={
                "base_version": base_version,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PreprocessingParams, direction="write"
                ),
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
                    PreprocessPreview,
                    parse_obj_as(
                        type_=PreprocessPreview,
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


class AsyncRawDatasetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def datasets_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[DatasetManifest]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DatasetManifest]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DatasetManifest],
                    parse_obj_as(
                        type_=typing.List[DatasetManifest],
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

    async def datasets_builtin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BuiltinDatasetInfo]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BuiltinDatasetInfo]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/builtin",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BuiltinDatasetInfo],
                    parse_obj_as(
                        type_=typing.List[BuiltinDatasetInfo],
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

    async def dataset_csv_create(
        self,
        *,
        dataset_id: str,
        display_name: str,
        expected_sha256: str,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : str

        expected_sha256 : str

        source : SourceRef

        options : typing.Optional[CsvOptions]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetManifest]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/csv",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "display_name": display_name,
                "expected_sha256": expected_sha256,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CsvOptions, direction="write"
                ),
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
                ),
                "split": convert_and_respect_annotation_metadata(
                    object_=split, annotation=DatasetImportDefaults, direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    async def dataset_csv_preview(
        self,
        *,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CsvInspection]:
        """
        Parameters
        ----------
        source : SourceRef

        options : typing.Optional[CsvOptions]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CsvInspection]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/csv/preview",
            method="POST",
            json={
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CsvOptions, direction="write"
                ),
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
                ),
                "split": convert_and_respect_annotation_metadata(
                    object_=split, annotation=DatasetImportDefaults, direction="write"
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
                    CsvInspection,
                    parse_obj_as(
                        type_=CsvInspection,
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

    async def dataset_import(
        self,
        *,
        source: SourceRef,
        dataset_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        mapping: typing.Optional[typing.Dict[str, str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        source : SourceRef

        dataset_id : typing.Optional[str]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        mapping : typing.Optional[typing.Dict[str, str]]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetManifest]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "display_name": display_name,
                "guard_samples": guard_samples,
                "mapping": mapping,
                "notes": notes,
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=SignalSpec, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=SourceRef, direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    async def dataset_import_builtin(
        self,
        *,
        name: str,
        dataset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        name : str

        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetManifest]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-builtin",
            method="POST",
            json={
                "dataset_id": dataset_id,
                "name": name,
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    async def dataset_import_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DatasetImportDefaults]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetImportDefaults]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-defaults",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetImportDefaults,
                    parse_obj_as(
                        type_=DatasetImportDefaults,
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

    async def import_roots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ImportRootInfo]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ImportRootInfo]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/import-roots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ImportRootInfo],
                    parse_obj_as(
                        type_=typing.List[ImportRootInfo],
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

    async def import_root_files(
        self,
        root_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[FileEntryInfo]]:
        """
        Parameters
        ----------
        root_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FileEntryInfo]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/import-roots/{encode_path_param(root_id)}/files",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileEntryInfo],
                    parse_obj_as(
                        type_=typing.List[FileEntryInfo],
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

    async def dataset_inspect(
        self, *, path: str, root_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SourceInfoOut]:
        """
        Parameters
        ----------
        path : str

        root_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SourceInfoOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/inspect",
            method="POST",
            json={
                "path": path,
                "root_id": root_id,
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
                    SourceInfoOut,
                    parse_obj_as(
                        type_=SourceInfoOut,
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

    async def dataset_upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UploadResult]:
        """
        Validate the entire CSV in quarantine before publishing an import reference.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/datasets/upload",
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
                    UploadResult,
                    parse_obj_as(
                        type_=UploadResult,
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

    async def dataset_get(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetManifest]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    async def dataset_analysis(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetAnalysis]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetAnalysis]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/analysis",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetAnalysis,
                    parse_obj_as(
                        type_=DatasetAnalysis,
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

    async def dataset_diagnostics_latest(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[DiagnosticReport]]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[DiagnosticReport]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[DiagnosticReport],
                    parse_obj_as(
                        type_=typing.Optional[DiagnosticReport],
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

    async def dataset_diagnostics_run(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DiagnosticReport]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiagnosticReport]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/diagnostics",
            method="POST",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiagnosticReport,
                    parse_obj_as(
                        type_=DiagnosticReport,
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

    async def dataset_update(
        self,
        dataset_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetManifest]:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : typing.Optional[str]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetManifest]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/manifest",
            method="POST",
            json={
                "display_name": display_name,
                "notes": notes,
                "origin": origin,
                "signal": convert_and_respect_annotation_metadata(
                    object_=signal, annotation=typing.Optional[SignalSpec], direction="write"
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
                    DatasetManifest,
                    parse_obj_as(
                        type_=DatasetManifest,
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

    async def dataset_preprocess(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetVersion]:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetVersion]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/preprocess",
            method="POST",
            json={
                "base_version": base_version,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PreprocessingParams, direction="write"
                ),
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
                    DatasetVersion,
                    parse_obj_as(
                        type_=DatasetVersion,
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

    async def dataset_preprocess_preview(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PreprocessPreview]:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PreprocessPreview]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/preprocess/preview",
            method="POST",
            json={
                "base_version": base_version,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PreprocessingParams, direction="write"
                ),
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
                    PreprocessPreview,
                    parse_obj_as(
                        type_=PreprocessPreview,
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
