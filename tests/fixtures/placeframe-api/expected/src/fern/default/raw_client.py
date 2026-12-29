

import contextlib
import datetime as dt
import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..types.axis_convention import AxisConvention
from ..types.capture_session_batch_update import CaptureSessionBatchUpdate
from ..types.capture_session_create import CaptureSessionCreate
from ..types.capture_session_manifest import CaptureSessionManifest
from ..types.capture_session_read import CaptureSessionRead
from ..types.capture_sessions_expanded import CaptureSessionsExpanded
from ..types.create_graph_response import CreateGraphResponse
from ..types.device_type import DeviceType
from ..types.get_capture_sessions400response import GetCaptureSessions400Response
from ..types.group_batch_create import GroupBatchCreate
from ..types.group_batch_update import GroupBatchUpdate
from ..types.group_create import GroupCreate
from ..types.group_read import GroupRead
from ..types.label_type import LabelType
from ..types.layer_batch_update import LayerBatchUpdate
from ..types.layer_read import LayerRead
from ..types.lease_response import LeaseResponse
from ..types.link_type import LinkType
from ..types.localization_evaluation_read import LocalizationEvaluationRead
from ..types.localization_map_batch_update import LocalizationMapBatchUpdate
from ..types.localization_map_read import LocalizationMapRead
from ..types.map_localization import MapLocalization
from ..types.node_batch_create import NodeBatchCreate
from ..types.node_batch_update import NodeBatchUpdate
from ..types.node_create import NodeCreate
from ..types.node_read import NodeRead
from ..types.pinhole_camera_config import PinholeCameraConfig
from ..types.reconstruction_create import ReconstructionCreate
from ..types.reconstruction_options import ReconstructionOptions
from ..types.reconstruction_read import ReconstructionRead
from ..types.reconstruction_status import ReconstructionStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDefaultClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_capture_sessions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CaptureSessionRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_capture_session(
        self,
        *,
        device_type: DeviceType,
        data: core.File,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        device_type : DeviceType

        data : core.File
            See core.File for more documentation

        id : typing.Optional[str]

        name : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaptureSessionRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="POST",
            data={
                "device_type": device_type,
                "id": id,
                "name": name,
                "recorded_at": json.dumps(jsonable_encoder(recorded_at)) if recorded_at is not OMIT else OMIT,
            },
            files={
                "data": data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CaptureSessionRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CaptureSessionBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionCreate],
        overwrite: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionCreate]

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CaptureSessionRead]]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "capture_sessions/bulk",
            method="POST",
            params={
                "overwrite": overwrite,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CaptureSessionCreate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_capture_sessions_expanded(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CaptureSessionsExpanded]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaptureSessionsExpanded]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "capture_sessions/expanded",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionsExpanded,
                    parse_obj_as(
                        type_=CaptureSessionsExpanded,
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

    def get_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaptureSessionRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_capture_session(
        self,
        id: str,
        *,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        device_type: typing.Optional[DeviceType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        id : str

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        device_type : typing.Optional[DeviceType]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaptureSessionRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="PATCH",
            json={
                "recorded_at": recorded_at,
                "device_type": device_type,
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
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_capture_session_reconstructions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}/reconstructions",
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
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    @contextlib.contextmanager
    def download_capture_session_tar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Stream Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/tar",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def get_capture_session_manifest_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Stream Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/manifest.json",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def get_capture_session_frames_csv(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Stream Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/frames.csv",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def get_capture_session_image(
        self, id: str, frame_timestamp: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        frame_timestamp : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Stream Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/images/{encode_path_param(frame_timestamp)}",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_capture_session_rig_config(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CaptureSessionManifest]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaptureSessionManifest]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}/rig_config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionManifest,
                    parse_obj_as(
                        type_=CaptureSessionManifest,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def request_lease(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[LeaseResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaseResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/leases/request",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaseResponse,
                    parse_obj_as(
                        type_=LeaseResponse,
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

    def update_progress(
        self,
        id: str,
        *,
        status: ReconstructionStatus,
        progress_current: typing.Optional[int] = OMIT,
        progress_total: typing.Optional[int] = OMIT,
        progress_attempt: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        status : ReconstructionStatus

        progress_current : typing.Optional[int]

        progress_total : typing.Optional[int]

        progress_attempt : typing.Optional[int]

        error : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/progress",
            method="PUT",
            json={
                "status": status,
                "progress_current": progress_current,
                "progress_total": progress_total,
                "progress_attempt": progress_attempt,
                "error": error,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def succeed_lease(
        self,
        id: str,
        *,
        total_images: typing.Optional[int] = OMIT,
        registered_images: typing.Optional[int] = OMIT,
        registration_rate: typing.Optional[float] = OMIT,
        num3d_points: typing.Optional[int] = OMIT,
        average_keypoints_per_image: typing.Optional[float] = OMIT,
        reprojection_pixel_error50th_percentile: typing.Optional[float] = OMIT,
        reprojection_pixel_error90th_percentile: typing.Optional[float] = OMIT,
        track_length50th_percentile: typing.Optional[float] = OMIT,
        percent_tracks_with_length_greater_than_or_equal_to3: typing.Optional[float] = OMIT,
        all_verified_matches: typing.Optional[int] = OMIT,
        all_verified_match_rate: typing.Optional[float] = OMIT,
        all_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        all_verified_match_inliers_median: typing.Optional[float] = OMIT,
        stereo_verified_matches: typing.Optional[int] = OMIT,
        stereo_verified_match_rate: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_median: typing.Optional[float] = OMIT,
        same_sensor_verified_matches: typing.Optional[int] = OMIT,
        same_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        cross_sensor_verified_matches: typing.Optional[int] = OMIT,
        cross_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        map_image_count: typing.Optional[int] = OMIT,
        map_point_count: typing.Optional[int] = OMIT,
        map_avg_track_length: typing.Optional[float] = OMIT,
        map_bounding_volume_m3: typing.Optional[float] = OMIT,
        map_viewpoint_diversity: typing.Optional[float] = OMIT,
        truth_alignment_rms_residual_m: typing.Optional[float] = OMIT,
        truth_alignment_max_residual_m: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        total_images : typing.Optional[int]
            Total number of input images considered for this reconstruction run.

        registered_images : typing.Optional[int]
            Number of images successfully registered into the final model.

        registration_rate : typing.Optional[float]
            Registration rate in percent: 100 × (registered_images / total_images). Computed after selecting the best reconstruction (max registered images).

        num3d_points : typing.Optional[int]
            Count of 3D points in the selected 'best' reconstruction.

        average_keypoints_per_image : typing.Optional[float]
            Average number of detected keypoints per image (after ALIKED extraction), computed across all images.

        reprojection_pixel_error50th_percentile : typing.Optional[float]
            Median (50th percentile) reprojection error in pixels across all valid 2D observations in registered images, measured using image.project_point(point3D.xyz) vs. observed 2D keypoint.

        reprojection_pixel_error90th_percentile : typing.Optional[float]
            90th percentile reprojection error in pixels across all valid 2D observations, computed the same way as the median.

        track_length50th_percentile : typing.Optional[float]
            Median (50th percentile) track length across 3D points in the selected model. Track length = number of distinct images observing the point.

        percent_tracks_with_length_greater_than_or_equal_to3 : typing.Optional[float]
            Percentage of 3D points whose track length is ≥ 3 (a common robustness threshold). Computed as 100 × (#points with length≥3 / #points).

        all_verified_matches : typing.Optional[int]
            Total number of verified matches across all image pairs.

        all_verified_match_rate : typing.Optional[float]
            Percentage of verified matches across all image pairs.

        all_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for all verified matches.

        all_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for all verified matches.

        stereo_verified_matches : typing.Optional[int]
            Number of verified matches for stereo pairs (same frame, different sensors).

        stereo_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for stereo pairs.

        stereo_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for stereo pairs.

        stereo_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for stereo pairs.

        same_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for same-sensor pairs (across frames).

        same_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for same-sensor pairs.

        cross_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for cross-sensor pairs (across frames).

        cross_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for cross-sensor pairs.

        map_image_count : typing.Optional[int]
            Number of registered images in the reconstruction.

        map_point_count : typing.Optional[int]
            Number of triangulated 3D points in the reconstruction.

        map_avg_track_length : typing.Optional[float]
            Mean number of image observations per 3D point. Coarse density-of-evidence proxy.

        map_bounding_volume_m3 : typing.Optional[float]
            Convex-hull volume of registered camera centers, in cubic meters. Captures spatial extent; complements image_count which only captures coverage density.

        map_viewpoint_diversity : typing.Optional[float]
            1 - |mean(unit viewing direction)| across registered cameras. Zero when all cameras face the same way; approaches one as viewing directions spread uniformly. Discriminates panoramic sweeps from single-viewpoint maps even when the rest of the metrics agree.

        truth_alignment_rms_residual_m : typing.Optional[float]
            RMS over registered cameras of ||T·c_map - c_truth|| in meters, where T is the rigid Umeyama alignment from map to truth applied during reconstruction. Diagnostic for VIO-truth quality: small (~cm) means the truth poses are internally consistent with the COLMAP geometry; large values indicate VIO drift, scale errors, or other capture-time pose noise that disqualifies the capture from calibration.

        truth_alignment_max_residual_m : typing.Optional[float]
            Maximum over registered cameras of ||T·c_map - c_truth|| in meters. Companion to the RMS field; surfaces single-frame outliers that the RMS would smooth over.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/succeed",
            method="PUT",
            json={
                "total_images": total_images,
                "registered_images": registered_images,
                "registration_rate": registration_rate,
                "num_3d_points": num3d_points,
                "average_keypoints_per_image": average_keypoints_per_image,
                "reprojection_pixel_error_50th_percentile": reprojection_pixel_error50th_percentile,
                "reprojection_pixel_error_90th_percentile": reprojection_pixel_error90th_percentile,
                "track_length_50th_percentile": track_length50th_percentile,
                "percent_tracks_with_length_greater_than_or_equal_to_3": percent_tracks_with_length_greater_than_or_equal_to3,
                "all_verified_matches": all_verified_matches,
                "all_verified_match_rate": all_verified_match_rate,
                "all_verified_match_inliers_mean": all_verified_match_inliers_mean,
                "all_verified_match_inliers_median": all_verified_match_inliers_median,
                "stereo_verified_matches": stereo_verified_matches,
                "stereo_verified_match_rate": stereo_verified_match_rate,
                "stereo_verified_match_inliers_mean": stereo_verified_match_inliers_mean,
                "stereo_verified_match_inliers_median": stereo_verified_match_inliers_median,
                "same_sensor_verified_matches": same_sensor_verified_matches,
                "same_sensor_verified_match_rate": same_sensor_verified_match_rate,
                "same_sensor_verified_match_inliers_mean": same_sensor_verified_match_inliers_mean,
                "same_sensor_verified_match_inliers_median": same_sensor_verified_match_inliers_median,
                "cross_sensor_verified_matches": cross_sensor_verified_matches,
                "cross_sensor_verified_match_rate": cross_sensor_verified_match_rate,
                "cross_sensor_verified_match_inliers_mean": cross_sensor_verified_match_inliers_mean,
                "cross_sensor_verified_match_inliers_median": cross_sensor_verified_match_inliers_median,
                "map_image_count": map_image_count,
                "map_point_count": map_point_count,
                "map_avg_track_length": map_avg_track_length,
                "map_bounding_volume_m3": map_bounding_volume_m3,
                "map_viewpoint_diversity": map_viewpoint_diversity,
                "truth_alignment_rms_residual_m": truth_alignment_rms_residual_m,
                "truth_alignment_max_residual_m": truth_alignment_max_residual_m,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def fail_lease(
        self, id: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/fail",
            method="PUT",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_reconstructions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ReconstructionRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        capture_session_ids : typing.Optional[typing.Sequence[str]]
            Optional list of capture session Ids to filter by

        capture_session_name : typing.Optional[str]
            Optional capture session name to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ReconstructionRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "reconstructions",
            method="GET",
            params={
                "ids": ids,
                "capture_session_ids": capture_session_ids,
                "capture_session_name": capture_session_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReconstructionRead],
                    parse_obj_as(
                        type_=typing.List[ReconstructionRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_reconstruction(
        self,
        *,
        create: ReconstructionCreate,
        options: typing.Optional[ReconstructionOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        create : ReconstructionCreate

        options : typing.Optional[ReconstructionOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReconstructionRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "reconstructions",
            method="POST",
            json={
                "create": convert_and_respect_annotation_metadata(
                    object_=create, annotation=ReconstructionCreate, direction="write"
                ),
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=ReconstructionOptions, direction="write"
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
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReconstructionRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_reconstruction_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}/localization_map",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def retry_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReconstructionRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}/retry",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    @contextlib.contextmanager
    def get_reconstruction_points(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Request fulfilled, document follows
        """
        with self._client_wrapper.httpx_client.stream(
            f"reconstructions/{encode_path_param(id)}/points",
            method="GET",
            params={
                "axis_convention": axis_convention,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def get_reconstruction_frame_poses(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Request fulfilled, document follows
        """
        with self._client_wrapper.httpx_client.stream(
            f"reconstructions/{encode_path_param(id)}/frame_poses",
            method="GET",
            params={
                "axis_convention": axis_convention,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        reconstruction_ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LocalizationMapRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        reconstruction_ids : typing.Optional[typing.Sequence[str]]
            Optional list of Reconstruction Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LocalizationMapRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="GET",
            params={
                "ids": ids,
                "reconstruction_ids": reconstruction_ids,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "radius": radius,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationMapRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationMapRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_localization_map(
        self,
        *,
        reconstruction_id: str,
        rotation_y: float,
        position_x: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_z: float,
        rotation_w: float,
        color: int,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        reconstruction_id : str

        rotation_y : float

        position_x : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_z : float

        rotation_w : float

        color : int

        id : typing.Optional[str]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LocalizationMapRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="POST",
            json={
                "reconstruction_id": reconstruction_id,
                "id": id,
                "rotation_y": rotation_y,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_z": rotation_z,
                "rotation_w": rotation_w,
                "color": color,
                "active": active,
                "lighting": lighting,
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
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_localization_maps(
        self,
        *,
        request: typing.Sequence[LocalizationMapBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LocalizationMapRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[LocalizationMapBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LocalizationMapRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[LocalizationMapBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationMapRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationMapRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LocalizationMapRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_localization_map(
        self,
        id: str,
        *,
        reconstruction_id: typing.Optional[str] = OMIT,
        rotation_y: typing.Optional[float] = OMIT,
        position_x: typing.Optional[float] = OMIT,
        position_y: typing.Optional[float] = OMIT,
        position_z: typing.Optional[float] = OMIT,
        rotation_x: typing.Optional[float] = OMIT,
        rotation_z: typing.Optional[float] = OMIT,
        rotation_w: typing.Optional[float] = OMIT,
        color: typing.Optional[int] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        id : str

        reconstruction_id : typing.Optional[str]

        rotation_y : typing.Optional[float]

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        rotation_x : typing.Optional[float]

        rotation_z : typing.Optional[float]

        rotation_w : typing.Optional[float]

        color : typing.Optional[int]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LocalizationMapRead]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="PATCH",
            json={
                "reconstruction_id": reconstruction_id,
                "rotation_y": rotation_y,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_z": rotation_z,
                "rotation_w": rotation_w,
                "color": color,
                "active": active,
                "lighting": lighting,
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
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def list_localization_evaluations(
        self,
        reconstruction_id: str,
        *,
        pipeline_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LocalizationEvaluationRead]]:
        """
        Parameters
        ----------
        reconstruction_id : str

        pipeline_version : typing.Optional[str]
            Optional pipeline_version to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LocalizationEvaluationRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(reconstruction_id)}/localization-evaluations",
            method="GET",
            params={
                "pipeline_version": pipeline_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationEvaluationRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationEvaluationRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def upsert_localization_evaluation(
        self,
        reconstruction_id_path_param: str,
        *,
        reconstruction_id: str,
        ransac_threshold: float,
        frame_timestamp: int,
        inlier_coverage: float,
        query_image_diagonal_px: float,
        reproj_error_median: float,
        inlier_ratio: float,
        retrieval_top_k: int,
        num_inliers: int,
        num_matches: int,
        num_correspondences: int,
        succeeded: bool,
        pipeline_version: str,
        id: typing.Optional[str] = OMIT,
        err_r_deg: typing.Optional[float] = OMIT,
        err_t_m: typing.Optional[float] = OMIT,
        pnp_covariance: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        se3residual: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LocalizationEvaluationRead]:
        """
        Parameters
        ----------
        reconstruction_id_path_param : str

        reconstruction_id : str

        ransac_threshold : float

        frame_timestamp : int

        inlier_coverage : float

        query_image_diagonal_px : float

        reproj_error_median : float

        inlier_ratio : float

        retrieval_top_k : int

        num_inliers : int

        num_matches : int

        num_correspondences : int

        succeeded : bool

        pipeline_version : str

        id : typing.Optional[str]

        err_r_deg : typing.Optional[float]

        err_t_m : typing.Optional[float]

        pnp_covariance : typing.Optional[typing.Sequence[typing.Any]]

        se3residual : typing.Optional[typing.Sequence[typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LocalizationEvaluationRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(reconstruction_id_path_param)}/localization-evaluations",
            method="POST",
            json={
                "reconstruction_id": reconstruction_id,
                "id": id,
                "ransac_threshold": ransac_threshold,
                "frame_timestamp": frame_timestamp,
                "inlier_coverage": inlier_coverage,
                "query_image_diagonal_px": query_image_diagonal_px,
                "reproj_error_median": reproj_error_median,
                "inlier_ratio": inlier_ratio,
                "retrieval_top_k": retrieval_top_k,
                "num_inliers": num_inliers,
                "num_matches": num_matches,
                "num_correspondences": num_correspondences,
                "succeeded": succeeded,
                "pipeline_version": pipeline_version,
                "err_r_deg": err_r_deg,
                "err_t_m": err_t_m,
                "pnp_covariance": pnp_covariance,
                "se3_residual": se3residual,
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
                    LocalizationEvaluationRead,
                    parse_obj_as(
                        type_=LocalizationEvaluationRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def localize_image(
        self,
        *,
        map_ids: typing.List[str],
        camera_config: PinholeCameraConfig,
        axis_convention: AxisConvention,
        image: core.File,
        retrieval_top_k: typing.Optional[int] = OMIT,
        ransac_threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MapLocalization]]:
        """
        Parameters
        ----------
        map_ids : typing.List[str]

        camera_config : PinholeCameraConfig

        axis_convention : AxisConvention

        image : core.File
            See core.File for more documentation

        retrieval_top_k : typing.Optional[int]

        ransac_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MapLocalization]]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "localize",
            method="POST",
            data={
                "axis_convention": axis_convention,
                "retrieval_top_k": retrieval_top_k,
                "ransac_threshold": ransac_threshold,
            },
            files={
                "map_ids": (None, json.dumps(jsonable_encoder(map_ids)), "application/json"),
                "camera_config": (None, json.dumps(jsonable_encoder(camera_config)), "application/json"),
                "image": image,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapLocalization],
                    parse_obj_as(
                        type_=typing.List[MapLocalization],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_localizer_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "localize/version",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_groups(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GroupRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "groups",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_group(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GroupRead]:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        parent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GroupRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "groups",
            method="POST",
            json={
                "id": id,
                "name": name,
                "parent_id": parent_id,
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
                    GroupRead,
                    parse_obj_as(
                        type_=GroupRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_groups(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        cascade: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        cascade : typing.Optional[bool]
            If true, recursively delete children.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "groups",
            method="DELETE",
            params={
                "ids": ids,
                "cascade": cascade,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_groups(
        self,
        *,
        request: typing.Sequence[GroupBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GroupRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "groups",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[GroupBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_groups_batch(
        self, *, request: typing.Sequence[GroupCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GroupRead]]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "groups/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[GroupCreate], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_layers(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LayerRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LayerRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "layers",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LayerRead],
                    parse_obj_as(
                        type_=typing.List[LayerRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_layer(
        self, *, name: str, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LayerRead]:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LayerRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "layers",
            method="POST",
            json={
                "id": id,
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
                    LayerRead,
                    parse_obj_as(
                        type_=LayerRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_layers(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "layers",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_layers(
        self,
        *,
        request: typing.Sequence[LayerBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LayerRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[LayerBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LayerRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "layers",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[LayerBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LayerRead],
                    parse_obj_as(
                        type_=typing.List[LayerRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def get_nodes(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[NodeRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "nodes",
            method="GET",
            params={
                "ids": ids,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "radius": radius,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_node(
        self,
        *,
        rotation_z: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_y: float,
        rotation_w: float,
        position_x: float,
        link_type: LinkType,
        label_type: LabelType,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        layer_id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        label_width: typing.Optional[float] = OMIT,
        label_height: typing.Optional[float] = OMIT,
        label_scale: typing.Optional[float] = OMIT,
        link: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NodeRead]:
        """
        Parameters
        ----------
        rotation_z : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_y : float

        rotation_w : float

        position_x : float

        link_type : LinkType

        label_type : LabelType

        id : typing.Optional[str]

        active : typing.Optional[bool]

        layer_id : typing.Optional[str]

        parent_id : typing.Optional[str]

        label_width : typing.Optional[float]

        label_height : typing.Optional[float]

        label_scale : typing.Optional[float]

        link : typing.Optional[str]

        label : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NodeRead]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "nodes",
            method="POST",
            json={
                "id": id,
                "rotation_z": rotation_z,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_y": rotation_y,
                "rotation_w": rotation_w,
                "position_x": position_x,
                "link_type": link_type,
                "label_type": label_type,
                "active": active,
                "layer_id": layer_id,
                "parent_id": parent_id,
                "label_width": label_width,
                "label_height": label_height,
                "label_scale": label_scale,
                "link": link,
                "label": label,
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
                    NodeRead,
                    parse_obj_as(
                        type_=NodeRead,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def delete_nodes(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "nodes",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def update_nodes(
        self,
        *,
        request: typing.Sequence[NodeBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[NodeRead]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "nodes",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[NodeBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_nodes_batch(
        self, *, request: typing.Sequence[NodeCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[NodeRead]]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "nodes/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[NodeCreate], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def create_graph(
        self,
        *,
        groups: typing.Optional[typing.Sequence[GroupBatchCreate]] = OMIT,
        nodes: typing.Optional[typing.Sequence[NodeBatchCreate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateGraphResponse]:
        """
        Parameters
        ----------
        groups : typing.Optional[typing.Sequence[GroupBatchCreate]]

        nodes : typing.Optional[typing.Sequence[NodeBatchCreate]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateGraphResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "graph",
            method="POST",
            json={
                "groups": convert_and_respect_annotation_metadata(
                    object_=groups, annotation=typing.Sequence[GroupBatchCreate], direction="write"
                ),
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[NodeBatchCreate], direction="write"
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
                    CreateGraphResponse,
                    parse_obj_as(
                        type_=CreateGraphResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    def push_zed_box_logs(
        self, *, entries: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        entries : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "zed-boxes/logs",
            method="POST",
            json={
                "entries": entries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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


class AsyncRawDefaultClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_capture_sessions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CaptureSessionRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_capture_session(
        self,
        *,
        device_type: DeviceType,
        data: core.File,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        device_type : DeviceType

        data : core.File
            See core.File for more documentation

        id : typing.Optional[str]

        name : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaptureSessionRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="POST",
            data={
                "device_type": device_type,
                "id": id,
                "name": name,
                "recorded_at": json.dumps(jsonable_encoder(recorded_at)) if recorded_at is not OMIT else OMIT,
            },
            files={
                "data": data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CaptureSessionRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "capture_sessions",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CaptureSessionBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionCreate],
        overwrite: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CaptureSessionRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionCreate]

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CaptureSessionRead]]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "capture_sessions/bulk",
            method="POST",
            params={
                "overwrite": overwrite,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[CaptureSessionCreate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CaptureSessionRead],
                    parse_obj_as(
                        type_=typing.List[CaptureSessionRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_capture_sessions_expanded(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CaptureSessionsExpanded]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaptureSessionsExpanded]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "capture_sessions/expanded",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionsExpanded,
                    parse_obj_as(
                        type_=CaptureSessionsExpanded,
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

    async def get_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaptureSessionRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_capture_session(
        self,
        id: str,
        *,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        device_type: typing.Optional[DeviceType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CaptureSessionRead]:
        """
        Parameters
        ----------
        id : str

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        device_type : typing.Optional[DeviceType]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaptureSessionRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}",
            method="PATCH",
            json={
                "recorded_at": recorded_at,
                "device_type": device_type,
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
                    CaptureSessionRead,
                    parse_obj_as(
                        type_=CaptureSessionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_capture_session_reconstructions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}/reconstructions",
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
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    @contextlib.asynccontextmanager
    async def download_capture_session_tar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Stream Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/tar",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def get_capture_session_manifest_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Stream Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/manifest.json",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def get_capture_session_frames_csv(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Stream Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/frames.csv",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def get_capture_session_image(
        self, id: str, frame_timestamp: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        frame_timestamp : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Stream Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"capture_sessions/{encode_path_param(id)}/images/{encode_path_param(frame_timestamp)}",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_capture_session_rig_config(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CaptureSessionManifest]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaptureSessionManifest]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"capture_sessions/{encode_path_param(id)}/rig_config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaptureSessionManifest,
                    parse_obj_as(
                        type_=CaptureSessionManifest,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def request_lease(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LeaseResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaseResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/leases/request",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaseResponse,
                    parse_obj_as(
                        type_=LeaseResponse,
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

    async def update_progress(
        self,
        id: str,
        *,
        status: ReconstructionStatus,
        progress_current: typing.Optional[int] = OMIT,
        progress_total: typing.Optional[int] = OMIT,
        progress_attempt: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        status : ReconstructionStatus

        progress_current : typing.Optional[int]

        progress_total : typing.Optional[int]

        progress_attempt : typing.Optional[int]

        error : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/progress",
            method="PUT",
            json={
                "status": status,
                "progress_current": progress_current,
                "progress_total": progress_total,
                "progress_attempt": progress_attempt,
                "error": error,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def succeed_lease(
        self,
        id: str,
        *,
        total_images: typing.Optional[int] = OMIT,
        registered_images: typing.Optional[int] = OMIT,
        registration_rate: typing.Optional[float] = OMIT,
        num3d_points: typing.Optional[int] = OMIT,
        average_keypoints_per_image: typing.Optional[float] = OMIT,
        reprojection_pixel_error50th_percentile: typing.Optional[float] = OMIT,
        reprojection_pixel_error90th_percentile: typing.Optional[float] = OMIT,
        track_length50th_percentile: typing.Optional[float] = OMIT,
        percent_tracks_with_length_greater_than_or_equal_to3: typing.Optional[float] = OMIT,
        all_verified_matches: typing.Optional[int] = OMIT,
        all_verified_match_rate: typing.Optional[float] = OMIT,
        all_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        all_verified_match_inliers_median: typing.Optional[float] = OMIT,
        stereo_verified_matches: typing.Optional[int] = OMIT,
        stereo_verified_match_rate: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_median: typing.Optional[float] = OMIT,
        same_sensor_verified_matches: typing.Optional[int] = OMIT,
        same_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        cross_sensor_verified_matches: typing.Optional[int] = OMIT,
        cross_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        map_image_count: typing.Optional[int] = OMIT,
        map_point_count: typing.Optional[int] = OMIT,
        map_avg_track_length: typing.Optional[float] = OMIT,
        map_bounding_volume_m3: typing.Optional[float] = OMIT,
        map_viewpoint_diversity: typing.Optional[float] = OMIT,
        truth_alignment_rms_residual_m: typing.Optional[float] = OMIT,
        truth_alignment_max_residual_m: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        total_images : typing.Optional[int]
            Total number of input images considered for this reconstruction run.

        registered_images : typing.Optional[int]
            Number of images successfully registered into the final model.

        registration_rate : typing.Optional[float]
            Registration rate in percent: 100 × (registered_images / total_images). Computed after selecting the best reconstruction (max registered images).

        num3d_points : typing.Optional[int]
            Count of 3D points in the selected 'best' reconstruction.

        average_keypoints_per_image : typing.Optional[float]
            Average number of detected keypoints per image (after ALIKED extraction), computed across all images.

        reprojection_pixel_error50th_percentile : typing.Optional[float]
            Median (50th percentile) reprojection error in pixels across all valid 2D observations in registered images, measured using image.project_point(point3D.xyz) vs. observed 2D keypoint.

        reprojection_pixel_error90th_percentile : typing.Optional[float]
            90th percentile reprojection error in pixels across all valid 2D observations, computed the same way as the median.

        track_length50th_percentile : typing.Optional[float]
            Median (50th percentile) track length across 3D points in the selected model. Track length = number of distinct images observing the point.

        percent_tracks_with_length_greater_than_or_equal_to3 : typing.Optional[float]
            Percentage of 3D points whose track length is ≥ 3 (a common robustness threshold). Computed as 100 × (#points with length≥3 / #points).

        all_verified_matches : typing.Optional[int]
            Total number of verified matches across all image pairs.

        all_verified_match_rate : typing.Optional[float]
            Percentage of verified matches across all image pairs.

        all_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for all verified matches.

        all_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for all verified matches.

        stereo_verified_matches : typing.Optional[int]
            Number of verified matches for stereo pairs (same frame, different sensors).

        stereo_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for stereo pairs.

        stereo_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for stereo pairs.

        stereo_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for stereo pairs.

        same_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for same-sensor pairs (across frames).

        same_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for same-sensor pairs.

        cross_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for cross-sensor pairs (across frames).

        cross_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for cross-sensor pairs.

        map_image_count : typing.Optional[int]
            Number of registered images in the reconstruction.

        map_point_count : typing.Optional[int]
            Number of triangulated 3D points in the reconstruction.

        map_avg_track_length : typing.Optional[float]
            Mean number of image observations per 3D point. Coarse density-of-evidence proxy.

        map_bounding_volume_m3 : typing.Optional[float]
            Convex-hull volume of registered camera centers, in cubic meters. Captures spatial extent; complements image_count which only captures coverage density.

        map_viewpoint_diversity : typing.Optional[float]
            1 - |mean(unit viewing direction)| across registered cameras. Zero when all cameras face the same way; approaches one as viewing directions spread uniformly. Discriminates panoramic sweeps from single-viewpoint maps even when the rest of the metrics agree.

        truth_alignment_rms_residual_m : typing.Optional[float]
            RMS over registered cameras of ||T·c_map - c_truth|| in meters, where T is the rigid Umeyama alignment from map to truth applied during reconstruction. Diagnostic for VIO-truth quality: small (~cm) means the truth poses are internally consistent with the COLMAP geometry; large values indicate VIO drift, scale errors, or other capture-time pose noise that disqualifies the capture from calibration.

        truth_alignment_max_residual_m : typing.Optional[float]
            Maximum over registered cameras of ||T·c_map - c_truth|| in meters. Companion to the RMS field; surfaces single-frame outliers that the RMS would smooth over.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/succeed",
            method="PUT",
            json={
                "total_images": total_images,
                "registered_images": registered_images,
                "registration_rate": registration_rate,
                "num_3d_points": num3d_points,
                "average_keypoints_per_image": average_keypoints_per_image,
                "reprojection_pixel_error_50th_percentile": reprojection_pixel_error50th_percentile,
                "reprojection_pixel_error_90th_percentile": reprojection_pixel_error90th_percentile,
                "track_length_50th_percentile": track_length50th_percentile,
                "percent_tracks_with_length_greater_than_or_equal_to_3": percent_tracks_with_length_greater_than_or_equal_to3,
                "all_verified_matches": all_verified_matches,
                "all_verified_match_rate": all_verified_match_rate,
                "all_verified_match_inliers_mean": all_verified_match_inliers_mean,
                "all_verified_match_inliers_median": all_verified_match_inliers_median,
                "stereo_verified_matches": stereo_verified_matches,
                "stereo_verified_match_rate": stereo_verified_match_rate,
                "stereo_verified_match_inliers_mean": stereo_verified_match_inliers_mean,
                "stereo_verified_match_inliers_median": stereo_verified_match_inliers_median,
                "same_sensor_verified_matches": same_sensor_verified_matches,
                "same_sensor_verified_match_rate": same_sensor_verified_match_rate,
                "same_sensor_verified_match_inliers_mean": same_sensor_verified_match_inliers_mean,
                "same_sensor_verified_match_inliers_median": same_sensor_verified_match_inliers_median,
                "cross_sensor_verified_matches": cross_sensor_verified_matches,
                "cross_sensor_verified_match_rate": cross_sensor_verified_match_rate,
                "cross_sensor_verified_match_inliers_mean": cross_sensor_verified_match_inliers_mean,
                "cross_sensor_verified_match_inliers_median": cross_sensor_verified_match_inliers_median,
                "map_image_count": map_image_count,
                "map_point_count": map_point_count,
                "map_avg_track_length": map_avg_track_length,
                "map_bounding_volume_m3": map_bounding_volume_m3,
                "map_viewpoint_diversity": map_viewpoint_diversity,
                "truth_alignment_rms_residual_m": truth_alignment_rms_residual_m,
                "truth_alignment_max_residual_m": truth_alignment_max_residual_m,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def fail_lease(
        self, id: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/leases/{encode_path_param(id)}/fail",
            method="PUT",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_reconstructions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ReconstructionRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        capture_session_ids : typing.Optional[typing.Sequence[str]]
            Optional list of capture session Ids to filter by

        capture_session_name : typing.Optional[str]
            Optional capture session name to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ReconstructionRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "reconstructions",
            method="GET",
            params={
                "ids": ids,
                "capture_session_ids": capture_session_ids,
                "capture_session_name": capture_session_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReconstructionRead],
                    parse_obj_as(
                        type_=typing.List[ReconstructionRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_reconstruction(
        self,
        *,
        create: ReconstructionCreate,
        options: typing.Optional[ReconstructionOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        create : ReconstructionCreate

        options : typing.Optional[ReconstructionOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReconstructionRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "reconstructions",
            method="POST",
            json={
                "create": convert_and_respect_annotation_metadata(
                    object_=create, annotation=ReconstructionCreate, direction="write"
                ),
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=ReconstructionOptions, direction="write"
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
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReconstructionRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_reconstruction_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}/localization_map",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def retry_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReconstructionRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReconstructionRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(id)}/retry",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReconstructionRead,
                    parse_obj_as(
                        type_=ReconstructionRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    @contextlib.asynccontextmanager
    async def get_reconstruction_points(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Request fulfilled, document follows
        """
        async with self._client_wrapper.httpx_client.stream(
            f"reconstructions/{encode_path_param(id)}/points",
            method="GET",
            params={
                "axis_convention": axis_convention,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def get_reconstruction_frame_poses(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Request fulfilled, document follows
        """
        async with self._client_wrapper.httpx_client.stream(
            f"reconstructions/{encode_path_param(id)}/frame_poses",
            method="GET",
            params={
                "axis_convention": axis_convention,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GetCaptureSessions400Response,
                                parse_obj_as(
                                    type_=GetCaptureSessions400Response,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        reconstruction_ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LocalizationMapRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        reconstruction_ids : typing.Optional[typing.Sequence[str]]
            Optional list of Reconstruction Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LocalizationMapRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="GET",
            params={
                "ids": ids,
                "reconstruction_ids": reconstruction_ids,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "radius": radius,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationMapRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationMapRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_localization_map(
        self,
        *,
        reconstruction_id: str,
        rotation_y: float,
        position_x: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_z: float,
        rotation_w: float,
        color: int,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        reconstruction_id : str

        rotation_y : float

        position_x : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_z : float

        rotation_w : float

        color : int

        id : typing.Optional[str]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LocalizationMapRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="POST",
            json={
                "reconstruction_id": reconstruction_id,
                "id": id,
                "rotation_y": rotation_y,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_z": rotation_z,
                "rotation_w": rotation_w,
                "color": color,
                "active": active,
                "lighting": lighting,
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
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_localization_maps(
        self,
        *,
        request: typing.Sequence[LocalizationMapBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LocalizationMapRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[LocalizationMapBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LocalizationMapRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localization-maps",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[LocalizationMapBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationMapRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationMapRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LocalizationMapRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_localization_map(
        self,
        id: str,
        *,
        reconstruction_id: typing.Optional[str] = OMIT,
        rotation_y: typing.Optional[float] = OMIT,
        position_x: typing.Optional[float] = OMIT,
        position_y: typing.Optional[float] = OMIT,
        position_z: typing.Optional[float] = OMIT,
        rotation_x: typing.Optional[float] = OMIT,
        rotation_z: typing.Optional[float] = OMIT,
        rotation_w: typing.Optional[float] = OMIT,
        color: typing.Optional[int] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LocalizationMapRead]:
        """
        Parameters
        ----------
        id : str

        reconstruction_id : typing.Optional[str]

        rotation_y : typing.Optional[float]

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        rotation_x : typing.Optional[float]

        rotation_z : typing.Optional[float]

        rotation_w : typing.Optional[float]

        color : typing.Optional[int]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LocalizationMapRead]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"localization-maps/{encode_path_param(id)}",
            method="PATCH",
            json={
                "reconstruction_id": reconstruction_id,
                "rotation_y": rotation_y,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_z": rotation_z,
                "rotation_w": rotation_w,
                "color": color,
                "active": active,
                "lighting": lighting,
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
                    LocalizationMapRead,
                    parse_obj_as(
                        type_=LocalizationMapRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def list_localization_evaluations(
        self,
        reconstruction_id: str,
        *,
        pipeline_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LocalizationEvaluationRead]]:
        """
        Parameters
        ----------
        reconstruction_id : str

        pipeline_version : typing.Optional[str]
            Optional pipeline_version to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LocalizationEvaluationRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(reconstruction_id)}/localization-evaluations",
            method="GET",
            params={
                "pipeline_version": pipeline_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LocalizationEvaluationRead],
                    parse_obj_as(
                        type_=typing.List[LocalizationEvaluationRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def upsert_localization_evaluation(
        self,
        reconstruction_id_path_param: str,
        *,
        reconstruction_id: str,
        ransac_threshold: float,
        frame_timestamp: int,
        inlier_coverage: float,
        query_image_diagonal_px: float,
        reproj_error_median: float,
        inlier_ratio: float,
        retrieval_top_k: int,
        num_inliers: int,
        num_matches: int,
        num_correspondences: int,
        succeeded: bool,
        pipeline_version: str,
        id: typing.Optional[str] = OMIT,
        err_r_deg: typing.Optional[float] = OMIT,
        err_t_m: typing.Optional[float] = OMIT,
        pnp_covariance: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        se3residual: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LocalizationEvaluationRead]:
        """
        Parameters
        ----------
        reconstruction_id_path_param : str

        reconstruction_id : str

        ransac_threshold : float

        frame_timestamp : int

        inlier_coverage : float

        query_image_diagonal_px : float

        reproj_error_median : float

        inlier_ratio : float

        retrieval_top_k : int

        num_inliers : int

        num_matches : int

        num_correspondences : int

        succeeded : bool

        pipeline_version : str

        id : typing.Optional[str]

        err_r_deg : typing.Optional[float]

        err_t_m : typing.Optional[float]

        pnp_covariance : typing.Optional[typing.Sequence[typing.Any]]

        se3residual : typing.Optional[typing.Sequence[typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LocalizationEvaluationRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"reconstructions/{encode_path_param(reconstruction_id_path_param)}/localization-evaluations",
            method="POST",
            json={
                "reconstruction_id": reconstruction_id,
                "id": id,
                "ransac_threshold": ransac_threshold,
                "frame_timestamp": frame_timestamp,
                "inlier_coverage": inlier_coverage,
                "query_image_diagonal_px": query_image_diagonal_px,
                "reproj_error_median": reproj_error_median,
                "inlier_ratio": inlier_ratio,
                "retrieval_top_k": retrieval_top_k,
                "num_inliers": num_inliers,
                "num_matches": num_matches,
                "num_correspondences": num_correspondences,
                "succeeded": succeeded,
                "pipeline_version": pipeline_version,
                "err_r_deg": err_r_deg,
                "err_t_m": err_t_m,
                "pnp_covariance": pnp_covariance,
                "se3_residual": se3residual,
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
                    LocalizationEvaluationRead,
                    parse_obj_as(
                        type_=LocalizationEvaluationRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def localize_image(
        self,
        *,
        map_ids: typing.List[str],
        camera_config: PinholeCameraConfig,
        axis_convention: AxisConvention,
        image: core.File,
        retrieval_top_k: typing.Optional[int] = OMIT,
        ransac_threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MapLocalization]]:
        """
        Parameters
        ----------
        map_ids : typing.List[str]

        camera_config : PinholeCameraConfig

        axis_convention : AxisConvention

        image : core.File
            See core.File for more documentation

        retrieval_top_k : typing.Optional[int]

        ransac_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MapLocalization]]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localize",
            method="POST",
            data={
                "axis_convention": axis_convention,
                "retrieval_top_k": retrieval_top_k,
                "ransac_threshold": ransac_threshold,
            },
            files={
                "map_ids": (None, json.dumps(jsonable_encoder(map_ids)), "application/json"),
                "camera_config": (None, json.dumps(jsonable_encoder(camera_config)), "application/json"),
                "image": image,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapLocalization],
                    parse_obj_as(
                        type_=typing.List[MapLocalization],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_localizer_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "localize/version",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_groups(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GroupRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "groups",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_group(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GroupRead]:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        parent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GroupRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "groups",
            method="POST",
            json={
                "id": id,
                "name": name,
                "parent_id": parent_id,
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
                    GroupRead,
                    parse_obj_as(
                        type_=GroupRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_groups(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        cascade: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        cascade : typing.Optional[bool]
            If true, recursively delete children.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "groups",
            method="DELETE",
            params={
                "ids": ids,
                "cascade": cascade,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_groups(
        self,
        *,
        request: typing.Sequence[GroupBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GroupRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "groups",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[GroupBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_groups_batch(
        self, *, request: typing.Sequence[GroupCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GroupRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GroupRead]]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "groups/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[GroupCreate], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GroupRead],
                    parse_obj_as(
                        type_=typing.List[GroupRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_layers(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LayerRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LayerRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "layers",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LayerRead],
                    parse_obj_as(
                        type_=typing.List[LayerRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_layer(
        self, *, name: str, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LayerRead]:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LayerRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "layers",
            method="POST",
            json={
                "id": id,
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
                    LayerRead,
                    parse_obj_as(
                        type_=LayerRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_layers(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "layers",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_layers(
        self,
        *,
        request: typing.Sequence[LayerBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LayerRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[LayerBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LayerRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "layers",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[LayerBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LayerRead],
                    parse_obj_as(
                        type_=typing.List[LayerRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def get_nodes(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[NodeRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nodes",
            method="GET",
            params={
                "ids": ids,
                "position_x": position_x,
                "position_y": position_y,
                "position_z": position_z,
                "radius": radius,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_node(
        self,
        *,
        rotation_z: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_y: float,
        rotation_w: float,
        position_x: float,
        link_type: LinkType,
        label_type: LabelType,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        layer_id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        label_width: typing.Optional[float] = OMIT,
        label_height: typing.Optional[float] = OMIT,
        label_scale: typing.Optional[float] = OMIT,
        link: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NodeRead]:
        """
        Parameters
        ----------
        rotation_z : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_y : float

        rotation_w : float

        position_x : float

        link_type : LinkType

        label_type : LabelType

        id : typing.Optional[str]

        active : typing.Optional[bool]

        layer_id : typing.Optional[str]

        parent_id : typing.Optional[str]

        label_width : typing.Optional[float]

        label_height : typing.Optional[float]

        label_scale : typing.Optional[float]

        link : typing.Optional[str]

        label : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NodeRead]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nodes",
            method="POST",
            json={
                "id": id,
                "rotation_z": rotation_z,
                "position_y": position_y,
                "position_z": position_z,
                "rotation_x": rotation_x,
                "rotation_y": rotation_y,
                "rotation_w": rotation_w,
                "position_x": position_x,
                "link_type": link_type,
                "label_type": label_type,
                "active": active,
                "layer_id": layer_id,
                "parent_id": parent_id,
                "label_width": label_width,
                "label_height": label_height,
                "label_scale": label_scale,
                "link": link,
                "label": label,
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
                    NodeRead,
                    parse_obj_as(
                        type_=NodeRead,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def delete_nodes(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nodes",
            method="DELETE",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def update_nodes(
        self,
        *,
        request: typing.Sequence[NodeBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[NodeRead]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nodes",
            method="PATCH",
            params={
                "allow_missing": allow_missing,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[NodeBatchUpdate], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_nodes_batch(
        self, *, request: typing.Sequence[NodeCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[NodeRead]]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[NodeRead]]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nodes/batch",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[NodeCreate], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[NodeRead],
                    parse_obj_as(
                        type_=typing.List[NodeRead],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def create_graph(
        self,
        *,
        groups: typing.Optional[typing.Sequence[GroupBatchCreate]] = OMIT,
        nodes: typing.Optional[typing.Sequence[NodeBatchCreate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateGraphResponse]:
        """
        Parameters
        ----------
        groups : typing.Optional[typing.Sequence[GroupBatchCreate]]

        nodes : typing.Optional[typing.Sequence[NodeBatchCreate]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateGraphResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "graph",
            method="POST",
            json={
                "groups": convert_and_respect_annotation_metadata(
                    object_=groups, annotation=typing.Sequence[GroupBatchCreate], direction="write"
                ),
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes, annotation=typing.Sequence[NodeBatchCreate], direction="write"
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
                    CreateGraphResponse,
                    parse_obj_as(
                        type_=CreateGraphResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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

    async def push_zed_box_logs(
        self, *, entries: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        entries : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "zed-boxes/logs",
            method="POST",
            json={
                "entries": entries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetCaptureSessions400Response,
                        parse_obj_as(
                            type_=GetCaptureSessions400Response,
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
