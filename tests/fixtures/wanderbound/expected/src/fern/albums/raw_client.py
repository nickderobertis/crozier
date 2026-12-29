

import contextlib
import typing
from json.decoder import JSONDecodeError
from logging import error, warning

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.http_sse._api import EventSource
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as, parse_sse_obj
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.album_chapter import AlbumChapter
from ..types.album_media import AlbumMedia
from ..types.album_meta import AlbumMeta
from ..types.date_range import DateRange
from ..types.http_validation_error import HttpValidationError
from ..types.print_bundle import PrintBundle
from ..types.segment import Segment
from ..types.segment_outline import SegmentOutline
from ..types.step_page_layout import StepPageLayout
from ..types.step_read import StepRead
from .types.album_update_hidden_headers_item import AlbumUpdateHiddenHeadersItem
from .types.album_update_media_resolution_warning_preset import AlbumUpdateMediaResolutionWarningPreset
from .types.boundary_adjust_handle import BoundaryAdjustHandle
from .types.generate_chapters_pdf_response_item import GenerateChaptersPdfResponseItem
from .types.generate_pdf_response_item import GeneratePdfResponseItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlbumsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def download_pdf(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/pdf/download/{encode_path_param(token)}",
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

    def read_album(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlbumMeta]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumMeta]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumMeta,
                    parse_obj_as(
                        type_=AlbumMeta,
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

    def update_album(
        self,
        aid: str,
        *,
        colors: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hidden_steps: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden_headers: typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]] = OMIT,
        maps_ranges: typing.Optional[typing.Sequence[DateRange]] = OMIT,
        chapters: typing.Optional[typing.Sequence[AlbumChapter]] = OMIT,
        font: typing.Optional[str] = OMIT,
        body_font: typing.Optional[str] = OMIT,
        safe_margin_mm: typing.Optional[int] = OMIT,
        show_page_numbers: typing.Optional[bool] = OMIT,
        interior_bleed_mm: typing.Optional[float] = OMIT,
        cover_bleed_mm: typing.Optional[float] = OMIT,
        media_resolution_warning_preset: typing.Optional[AlbumUpdateMediaResolutionWarningPreset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumMeta]:
        """
        Parameters
        ----------
        aid : str

        colors : typing.Optional[typing.Dict[str, typing.Any]]

        hidden_steps : typing.Optional[typing.Sequence[int]]

        hidden_headers : typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]]

        maps_ranges : typing.Optional[typing.Sequence[DateRange]]

        chapters : typing.Optional[typing.Sequence[AlbumChapter]]

        font : typing.Optional[str]

        body_font : typing.Optional[str]

        safe_margin_mm : typing.Optional[int]

        show_page_numbers : typing.Optional[bool]

        interior_bleed_mm : typing.Optional[float]

        cover_bleed_mm : typing.Optional[float]

        media_resolution_warning_preset : typing.Optional[AlbumUpdateMediaResolutionWarningPreset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumMeta]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}",
            method="PATCH",
            json={
                "colors": colors,
                "hidden_steps": hidden_steps,
                "hidden_headers": hidden_headers,
                "maps_ranges": maps_ranges,
                "chapters": convert_and_respect_annotation_metadata(
                    object_=chapters, annotation=typing.Optional[typing.Sequence[AlbumChapter]], direction="write"
                ),
                "font": font,
                "body_font": body_font,
                "safe_margin_mm": safe_margin_mm,
                "show_page_numbers": show_page_numbers,
                "interior_bleed_mm": interior_bleed_mm,
                "cover_bleed_mm": cover_bleed_mm,
                "media_resolution_warning_preset": media_resolution_warning_preset,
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
                    AlbumMeta,
                    parse_obj_as(
                        type_=AlbumMeta,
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

    def read_media(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AlbumMedia]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AlbumMedia]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/media",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlbumMedia],
                    parse_obj_as(
                        type_=typing.List[AlbumMedia],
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

    def read_steps(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[StepRead]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[StepRead]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[StepRead],
                    parse_obj_as(
                        type_=typing.List[StepRead],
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

    def read_segments(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SegmentOutline]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SegmentOutline]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SegmentOutline],
                    parse_obj_as(
                        type_=typing.List[SegmentOutline],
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

    def read_segment_points(
        self, aid: str, *, from_time: float, to_time: float, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Segment]]:
        """
        Parameters
        ----------
        aid : str

        from_time : float

        to_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Segment]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments/points",
            method="GET",
            params={
                "from_time": from_time,
                "to_time": to_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Segment],
                    parse_obj_as(
                        type_=typing.List[Segment],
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

    def update_step(
        self,
        aid: str,
        sid: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StepRead]:
        """
        Parameters
        ----------
        aid : str

        sid : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StepRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps/{encode_path_param(sid)}",
            method="PATCH",
            json={
                "name": name,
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
                    StepRead,
                    parse_obj_as(
                        type_=StepRead,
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

    def update_step_media_layout(
        self,
        aid: str,
        sid: int,
        *,
        pages: typing.Sequence[StepPageLayout],
        unused: typing.Sequence[str],
        cover: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StepRead]:
        """
        Parameters
        ----------
        aid : str

        sid : int

        pages : typing.Sequence[StepPageLayout]

        unused : typing.Sequence[str]

        cover : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StepRead]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps/{encode_path_param(sid)}/media-layout",
            method="PUT",
            json={
                "cover": cover,
                "pages": convert_and_respect_annotation_metadata(
                    object_=pages, annotation=typing.Sequence[StepPageLayout], direction="write"
                ),
                "unused": unused,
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
                    StepRead,
                    parse_obj_as(
                        type_=StepRead,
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

    def adjust_segment_boundary(
        self,
        aid: str,
        *,
        start_time: float,
        end_time: float,
        handle: BoundaryAdjustHandle,
        new_boundary_time: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[SegmentOutline]]:
        """
        Parameters
        ----------
        aid : str

        start_time : float

        end_time : float

        handle : BoundaryAdjustHandle

        new_boundary_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SegmentOutline]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments/adjust-boundary",
            method="PATCH",
            json={
                "start_time": start_time,
                "end_time": end_time,
                "handle": handle,
                "new_boundary_time": new_boundary_time,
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
                    typing.List[SegmentOutline],
                    parse_obj_as(
                        type_=typing.List[SegmentOutline],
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

    def read_print_bundle(
        self, aid: str, *, chapter: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PrintBundle]:
        """
        Parameters
        ----------
        aid : str

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PrintBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/print-bundle",
            method="GET",
            params={
                "chapter": chapter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PrintBundle,
                    parse_obj_as(
                        type_=PrintBundle,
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

    @contextlib.contextmanager
    def generate_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        chapter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[typing.List[GeneratePdfResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[HttpResponse[typing.Iterator[typing.List[GeneratePdfResponseItem]]]]
            Successful Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/pdf/generate",
            method="POST",
            params={
                "dark": dark,
                "chapter": chapter,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[typing.List[GeneratePdfResponseItem]]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[GeneratePdfResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[GeneratePdfResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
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
    def generate_chapters_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        separate: typing.Optional[bool] = None,
        chapters: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[typing.List[GenerateChaptersPdfResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        separate : typing.Optional[bool]

        chapters : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[HttpResponse[typing.Iterator[typing.List[GenerateChaptersPdfResponseItem]]]]
            Successful Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/pdf/generate-chapters",
            method="POST",
            params={
                "dark": dark,
                "separate": separate,
                "chapters": chapters,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[typing.List[GenerateChaptersPdfResponseItem]]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[GenerateChaptersPdfResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[GenerateChaptersPdfResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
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


class AsyncRawAlbumsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def download_pdf(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/pdf/download/{encode_path_param(token)}",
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

    async def read_album(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlbumMeta]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumMeta]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumMeta,
                    parse_obj_as(
                        type_=AlbumMeta,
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

    async def update_album(
        self,
        aid: str,
        *,
        colors: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hidden_steps: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden_headers: typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]] = OMIT,
        maps_ranges: typing.Optional[typing.Sequence[DateRange]] = OMIT,
        chapters: typing.Optional[typing.Sequence[AlbumChapter]] = OMIT,
        font: typing.Optional[str] = OMIT,
        body_font: typing.Optional[str] = OMIT,
        safe_margin_mm: typing.Optional[int] = OMIT,
        show_page_numbers: typing.Optional[bool] = OMIT,
        interior_bleed_mm: typing.Optional[float] = OMIT,
        cover_bleed_mm: typing.Optional[float] = OMIT,
        media_resolution_warning_preset: typing.Optional[AlbumUpdateMediaResolutionWarningPreset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumMeta]:
        """
        Parameters
        ----------
        aid : str

        colors : typing.Optional[typing.Dict[str, typing.Any]]

        hidden_steps : typing.Optional[typing.Sequence[int]]

        hidden_headers : typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]]

        maps_ranges : typing.Optional[typing.Sequence[DateRange]]

        chapters : typing.Optional[typing.Sequence[AlbumChapter]]

        font : typing.Optional[str]

        body_font : typing.Optional[str]

        safe_margin_mm : typing.Optional[int]

        show_page_numbers : typing.Optional[bool]

        interior_bleed_mm : typing.Optional[float]

        cover_bleed_mm : typing.Optional[float]

        media_resolution_warning_preset : typing.Optional[AlbumUpdateMediaResolutionWarningPreset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumMeta]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}",
            method="PATCH",
            json={
                "colors": colors,
                "hidden_steps": hidden_steps,
                "hidden_headers": hidden_headers,
                "maps_ranges": maps_ranges,
                "chapters": convert_and_respect_annotation_metadata(
                    object_=chapters, annotation=typing.Optional[typing.Sequence[AlbumChapter]], direction="write"
                ),
                "font": font,
                "body_font": body_font,
                "safe_margin_mm": safe_margin_mm,
                "show_page_numbers": show_page_numbers,
                "interior_bleed_mm": interior_bleed_mm,
                "cover_bleed_mm": cover_bleed_mm,
                "media_resolution_warning_preset": media_resolution_warning_preset,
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
                    AlbumMeta,
                    parse_obj_as(
                        type_=AlbumMeta,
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

    async def read_media(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AlbumMedia]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AlbumMedia]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/media",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlbumMedia],
                    parse_obj_as(
                        type_=typing.List[AlbumMedia],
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

    async def read_steps(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[StepRead]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[StepRead]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[StepRead],
                    parse_obj_as(
                        type_=typing.List[StepRead],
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

    async def read_segments(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SegmentOutline]]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SegmentOutline]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SegmentOutline],
                    parse_obj_as(
                        type_=typing.List[SegmentOutline],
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

    async def read_segment_points(
        self, aid: str, *, from_time: float, to_time: float, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Segment]]:
        """
        Parameters
        ----------
        aid : str

        from_time : float

        to_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Segment]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments/points",
            method="GET",
            params={
                "from_time": from_time,
                "to_time": to_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Segment],
                    parse_obj_as(
                        type_=typing.List[Segment],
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

    async def update_step(
        self,
        aid: str,
        sid: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StepRead]:
        """
        Parameters
        ----------
        aid : str

        sid : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StepRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps/{encode_path_param(sid)}",
            method="PATCH",
            json={
                "name": name,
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
                    StepRead,
                    parse_obj_as(
                        type_=StepRead,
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

    async def update_step_media_layout(
        self,
        aid: str,
        sid: int,
        *,
        pages: typing.Sequence[StepPageLayout],
        unused: typing.Sequence[str],
        cover: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StepRead]:
        """
        Parameters
        ----------
        aid : str

        sid : int

        pages : typing.Sequence[StepPageLayout]

        unused : typing.Sequence[str]

        cover : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StepRead]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/steps/{encode_path_param(sid)}/media-layout",
            method="PUT",
            json={
                "cover": cover,
                "pages": convert_and_respect_annotation_metadata(
                    object_=pages, annotation=typing.Sequence[StepPageLayout], direction="write"
                ),
                "unused": unused,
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
                    StepRead,
                    parse_obj_as(
                        type_=StepRead,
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

    async def adjust_segment_boundary(
        self,
        aid: str,
        *,
        start_time: float,
        end_time: float,
        handle: BoundaryAdjustHandle,
        new_boundary_time: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[SegmentOutline]]:
        """
        Parameters
        ----------
        aid : str

        start_time : float

        end_time : float

        handle : BoundaryAdjustHandle

        new_boundary_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SegmentOutline]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/segments/adjust-boundary",
            method="PATCH",
            json={
                "start_time": start_time,
                "end_time": end_time,
                "handle": handle,
                "new_boundary_time": new_boundary_time,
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
                    typing.List[SegmentOutline],
                    parse_obj_as(
                        type_=typing.List[SegmentOutline],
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

    async def read_print_bundle(
        self, aid: str, *, chapter: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PrintBundle]:
        """
        Parameters
        ----------
        aid : str

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PrintBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/print-bundle",
            method="GET",
            params={
                "chapter": chapter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PrintBundle,
                    parse_obj_as(
                        type_=PrintBundle,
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

    @contextlib.asynccontextmanager
    async def generate_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        chapter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[GeneratePdfResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[GeneratePdfResponseItem]]]]
            Successful Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/pdf/generate",
            method="POST",
            params={
                "dark": dark,
                "chapter": chapter,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[typing.List[GeneratePdfResponseItem]]]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[GeneratePdfResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[GeneratePdfResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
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
    async def generate_chapters_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        separate: typing.Optional[bool] = None,
        chapters: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[GenerateChaptersPdfResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        separate : typing.Optional[bool]

        chapters : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[GenerateChaptersPdfResponseItem]]]]
            Successful Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/pdf/generate-chapters",
            method="POST",
            params={
                "dark": dark,
                "separate": separate,
                "chapters": chapters,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[
                typing.AsyncIterator[typing.List[GenerateChaptersPdfResponseItem]]
            ]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[GenerateChaptersPdfResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[GenerateChaptersPdfResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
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
