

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
from ..errors.bad_request_error import BadRequestError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clip import Clip
from ..types.clip_webhook import ClipWebhook
from ..types.render_video_clip_response import RenderVideoClipResponse
from ..types.render_video_crop import RenderVideoCrop
from ..types.webhook import Webhook
from .types.create_clips_response import CreateClipsResponse
from .types.get_auto_clips_response import GetAutoClipsResponse
from .types.render_clips_response import RenderClipsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawClipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_clips(
        self,
        *,
        source_media_id: str,
        prompt: typing.Optional[str] = OMIT,
        webhook: typing.Optional[ClipWebhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateClipsResponse]:
        """
        Create clips from a video based on query/prompt

        Parameters
        ----------
        source_media_id : str
            media_id for audio/video from which clips needs to be created

        prompt : typing.Optional[str]
            (Optional) query to identify clips in the video.

        webhook : typing.Optional[ClipWebhook]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateClipsResponse]
            Clip workflow initiated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "auto_clips",
            method="POST",
            json={
                "source_media_id": source_media_id,
                "prompt": prompt,
                "webhook": convert_and_respect_annotation_metadata(
                    object_=webhook, annotation=ClipWebhook, direction="write"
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
                    CreateClipsResponse,
                    parse_obj_as(
                        type_=CreateClipsResponse,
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

    def get_auto_clips(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetAutoClipsResponse]:
        """
        Get clips created by auto clip API

        Parameters
        ----------
        run_id : str
            Reference id received from [Create Auto Clip](/reference/api/endpoint/clips/auto_clips) API

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAutoClipsResponse]
            Auto Clips
        """
        _response = self._client_wrapper.httpx_client.request(
            f"auto_clips/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAutoClipsResponse,
                    parse_obj_as(
                        type_=GetAutoClipsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def create_clip(
        self,
        *,
        start_time_ms: float,
        end_time_ms: float,
        from_media_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Clip]:
        """
        Create custom clip

        Parameters
        ----------
        start_time_ms : float
            Start time (milliseconds) of clip in source media

        end_time_ms : float
            End time (milliseconds) of clip in source media

        from_media_id : typing.Optional[str]
            Source media to create clips from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Clip]
            Clip workflow initiated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "clip",
            method="POST",
            json={
                "from_media_id": from_media_id,
                "start_time_ms": start_time_ms,
                "end_time_ms": end_time_ms,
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
                    Clip,
                    parse_obj_as(
                        type_=Clip,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def get_clip(self, clip_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Clip]:
        """
        Get Clips by Id

        Parameters
        ----------
        clip_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Clip]
            Clip workflow initiated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Clip,
                    parse_obj_as(
                        type_=Clip,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def render_clips(
        self,
        clip_id: str,
        *,
        webhook: typing.Optional[Webhook] = OMIT,
        crop: typing.Optional[RenderVideoCrop] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RenderClipsResponse]:
        """
        Render clip into a video

        Parameters
        ----------
        clip_id : str

        webhook : typing.Optional[Webhook]

        crop : typing.Optional[RenderVideoCrop]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderClipsResponse]
            Render Clip initiated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}/render_video",
            method="POST",
            json={
                "webhook": convert_and_respect_annotation_metadata(
                    object_=webhook, annotation=Webhook, direction="write"
                ),
                "crop": convert_and_respect_annotation_metadata(
                    object_=crop, annotation=RenderVideoCrop, direction="write"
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
                    RenderClipsResponse,
                    parse_obj_as(
                        type_=RenderClipsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def check_render_status(
        self, clip_id: str, render_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RenderVideoClipResponse]:
        """
        Check video clip render status

        Parameters
        ----------
        clip_id : str
            Clip Id

        render_id : str
            Reference id received from [Render Video Clip](/reference/api/endpoint/clips/render_video_clip) API

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderVideoClipResponse]
            Check render status response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}/render/{encode_path_param(render_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderVideoClipResponse,
                    parse_obj_as(
                        type_=RenderVideoClipResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawClipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_clips(
        self,
        *,
        source_media_id: str,
        prompt: typing.Optional[str] = OMIT,
        webhook: typing.Optional[ClipWebhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateClipsResponse]:
        """
        Create clips from a video based on query/prompt

        Parameters
        ----------
        source_media_id : str
            media_id for audio/video from which clips needs to be created

        prompt : typing.Optional[str]
            (Optional) query to identify clips in the video.

        webhook : typing.Optional[ClipWebhook]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateClipsResponse]
            Clip workflow initiated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "auto_clips",
            method="POST",
            json={
                "source_media_id": source_media_id,
                "prompt": prompt,
                "webhook": convert_and_respect_annotation_metadata(
                    object_=webhook, annotation=ClipWebhook, direction="write"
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
                    CreateClipsResponse,
                    parse_obj_as(
                        type_=CreateClipsResponse,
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

    async def get_auto_clips(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetAutoClipsResponse]:
        """
        Get clips created by auto clip API

        Parameters
        ----------
        run_id : str
            Reference id received from [Create Auto Clip](/reference/api/endpoint/clips/auto_clips) API

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAutoClipsResponse]
            Auto Clips
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"auto_clips/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAutoClipsResponse,
                    parse_obj_as(
                        type_=GetAutoClipsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def create_clip(
        self,
        *,
        start_time_ms: float,
        end_time_ms: float,
        from_media_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Clip]:
        """
        Create custom clip

        Parameters
        ----------
        start_time_ms : float
            Start time (milliseconds) of clip in source media

        end_time_ms : float
            End time (milliseconds) of clip in source media

        from_media_id : typing.Optional[str]
            Source media to create clips from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Clip]
            Clip workflow initiated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clip",
            method="POST",
            json={
                "from_media_id": from_media_id,
                "start_time_ms": start_time_ms,
                "end_time_ms": end_time_ms,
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
                    Clip,
                    parse_obj_as(
                        type_=Clip,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def get_clip(
        self, clip_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Clip]:
        """
        Get Clips by Id

        Parameters
        ----------
        clip_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Clip]
            Clip workflow initiated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Clip,
                    parse_obj_as(
                        type_=Clip,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def render_clips(
        self,
        clip_id: str,
        *,
        webhook: typing.Optional[Webhook] = OMIT,
        crop: typing.Optional[RenderVideoCrop] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RenderClipsResponse]:
        """
        Render clip into a video

        Parameters
        ----------
        clip_id : str

        webhook : typing.Optional[Webhook]

        crop : typing.Optional[RenderVideoCrop]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderClipsResponse]
            Render Clip initiated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}/render_video",
            method="POST",
            json={
                "webhook": convert_and_respect_annotation_metadata(
                    object_=webhook, annotation=Webhook, direction="write"
                ),
                "crop": convert_and_respect_annotation_metadata(
                    object_=crop, annotation=RenderVideoCrop, direction="write"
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
                    RenderClipsResponse,
                    parse_obj_as(
                        type_=RenderClipsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def check_render_status(
        self, clip_id: str, render_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RenderVideoClipResponse]:
        """
        Check video clip render status

        Parameters
        ----------
        clip_id : str
            Clip Id

        render_id : str
            Reference id received from [Render Video Clip](/reference/api/endpoint/clips/render_video_clip) API

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderVideoClipResponse]
            Check render status response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clip/{encode_path_param(clip_id)}/render/{encode_path_param(render_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderVideoClipResponse,
                    parse_obj_as(
                        type_=RenderVideoClipResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
