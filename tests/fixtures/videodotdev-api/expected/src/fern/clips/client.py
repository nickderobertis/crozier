

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.clip import Clip
from ..types.clip_webhook import ClipWebhook
from ..types.render_video_clip_response import RenderVideoClipResponse
from ..types.render_video_crop import RenderVideoCrop
from ..types.webhook import Webhook
from .raw_client import AsyncRawClipsClient, RawClipsClient
from .types.create_clips_response import CreateClipsResponse
from .types.get_auto_clips_response import GetAutoClipsResponse
from .types.render_clips_response import RenderClipsResponse


OMIT = typing.cast(typing.Any, ...)


class ClipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClipsClient
        """
        return self._raw_client

    def create_clips(
        self,
        *,
        source_media_id: str,
        prompt: typing.Optional[str] = OMIT,
        webhook: typing.Optional[ClipWebhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClipsResponse:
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
        CreateClipsResponse
            Clip workflow initiated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.create_clips(
            source_media_id="source_media_id",
        )
        """
        _response = self._raw_client.create_clips(
            source_media_id=source_media_id, prompt=prompt, webhook=webhook, request_options=request_options
        )
        return _response.data

    def get_auto_clips(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAutoClipsResponse:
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
        GetAutoClipsResponse
            Auto Clips

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.get_auto_clips(
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_auto_clips(run_id, request_options=request_options)
        return _response.data

    def create_clip(
        self,
        *,
        start_time_ms: float,
        end_time_ms: float,
        from_media_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Clip:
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
        Clip
            Clip workflow initiated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.create_clip(
            start_time_ms=1.1,
            end_time_ms=1.1,
        )
        """
        _response = self._raw_client.create_clip(
            start_time_ms=start_time_ms,
            end_time_ms=end_time_ms,
            from_media_id=from_media_id,
            request_options=request_options,
        )
        return _response.data

    def get_clip(self, clip_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Clip:
        """
        Get Clips by Id

        Parameters
        ----------
        clip_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Clip
            Clip workflow initiated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.get_clip(
            clip_id="clip_id",
        )
        """
        _response = self._raw_client.get_clip(clip_id, request_options=request_options)
        return _response.data

    def render_clips(
        self,
        clip_id: str,
        *,
        webhook: typing.Optional[Webhook] = OMIT,
        crop: typing.Optional[RenderVideoCrop] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderClipsResponse:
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
        RenderClipsResponse
            Render Clip initiated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.render_clips(
            clip_id="clip_id",
        )
        """
        _response = self._raw_client.render_clips(clip_id, webhook=webhook, crop=crop, request_options=request_options)
        return _response.data

    def check_render_status(
        self, clip_id: str, render_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderVideoClipResponse:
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
        RenderVideoClipResponse
            Check render status response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clips.check_render_status(
            clip_id="clip_id",
            render_id="render_id",
        )
        """
        _response = self._raw_client.check_render_status(clip_id, render_id, request_options=request_options)
        return _response.data


class AsyncClipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClipsClient
        """
        return self._raw_client

    async def create_clips(
        self,
        *,
        source_media_id: str,
        prompt: typing.Optional[str] = OMIT,
        webhook: typing.Optional[ClipWebhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClipsResponse:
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
        CreateClipsResponse
            Clip workflow initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.create_clips(
                source_media_id="source_media_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_clips(
            source_media_id=source_media_id, prompt=prompt, webhook=webhook, request_options=request_options
        )
        return _response.data

    async def get_auto_clips(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAutoClipsResponse:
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
        GetAutoClipsResponse
            Auto Clips

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.get_auto_clips(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auto_clips(run_id, request_options=request_options)
        return _response.data

    async def create_clip(
        self,
        *,
        start_time_ms: float,
        end_time_ms: float,
        from_media_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Clip:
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
        Clip
            Clip workflow initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.create_clip(
                start_time_ms=1.1,
                end_time_ms=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_clip(
            start_time_ms=start_time_ms,
            end_time_ms=end_time_ms,
            from_media_id=from_media_id,
            request_options=request_options,
        )
        return _response.data

    async def get_clip(self, clip_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Clip:
        """
        Get Clips by Id

        Parameters
        ----------
        clip_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Clip
            Clip workflow initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.get_clip(
                clip_id="clip_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_clip(clip_id, request_options=request_options)
        return _response.data

    async def render_clips(
        self,
        clip_id: str,
        *,
        webhook: typing.Optional[Webhook] = OMIT,
        crop: typing.Optional[RenderVideoCrop] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderClipsResponse:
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
        RenderClipsResponse
            Render Clip initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.render_clips(
                clip_id="clip_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.render_clips(
            clip_id, webhook=webhook, crop=crop, request_options=request_options
        )
        return _response.data

    async def check_render_status(
        self, clip_id: str, render_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderVideoClipResponse:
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
        RenderVideoClipResponse
            Check render status response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clips.check_render_status(
                clip_id="clip_id",
                render_id="render_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_render_status(clip_id, render_id, request_options=request_options)
        return _response.data
