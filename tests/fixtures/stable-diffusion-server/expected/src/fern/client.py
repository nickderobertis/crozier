

import typing

import httpx
from . import core
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.auth_token import AuthToken
from .types.create_task_task_post_request import CreateTaskTaskPostRequest
from .types.get_endpoint_img2img_get_request_params_type import GetEndpointImg2ImgGetRequestParamsType
from .types.get_endpoint_img2img_get_request_scheduler import GetEndpointImg2ImgGetRequestScheduler
from .types.get_endpoint_inpaint_get_request_params_type import GetEndpointInpaintGetRequestParamsType
from .types.get_endpoint_inpaint_get_request_scheduler import GetEndpointInpaintGetRequestScheduler
from .types.get_endpoint_txt2img_get_request_params_type import GetEndpointTxt2ImgGetRequestParamsType
from .types.get_endpoint_txt2img_get_request_scheduler import GetEndpointTxt2ImgGetRequestScheduler
from .types.poll_task_status_task_task_id_get_response import PollTaskStatusTaskTaskIdGetResponse
from .types.user_base import UserBase


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def post_blob_blob_post(
        self, *, blob_data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        blob_data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_blob_blob_post()
        """
        _response = self._raw_client.post_blob_blob_post(blob_data=blob_data, request_options=request_options)
        return _response.data

    def get_endpoint_img2img_get(
        self,
        *,
        prompt: str,
        initial_image: str,
        params_type: typing.Optional[GetEndpointImg2ImgGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointImg2ImgGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        strength: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        initial_image : str
            The image to use as input for image generation. The image must have a width and height divisible by 8.

        params_type : typing.Optional[GetEndpointImg2ImgGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/').

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointImg2ImgGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        strength : typing.Optional[float]
            Conceptually, indicates how much to transform the image. The image will be used as a starting point, adding more noise to it the larger the `strength`. The number of denoising steps depends on the amount of noise initially added. When `strength` is 1, it becomes pure noise, and the denoising process will run for the full number of iterations specified in `steps`. A value of 1, therefore, works like Txt2Img, essentially ignoring the reference image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_endpoint_img2img_get(
            prompt="prompt",
            initial_image="initial_image",
        )
        """
        _response = self._raw_client.get_endpoint_img2img_get(
            prompt=prompt,
            initial_image=initial_image,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            strength=strength,
            request_options=request_options,
        )
        return _response.data

    def get_endpoint_inpaint_get(
        self,
        *,
        prompt: str,
        initial_image: str,
        mask: str,
        params_type: typing.Optional[GetEndpointInpaintGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointInpaintGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        initial_image : str
            The image to use as input for image generation. It must have a width and height divisible by 8.

        mask : str
            The mask to use for image generation. It must have the same width and height as the initial image. It will be converted to a black-and-white image, wherein white indicates the area to be inpainted.

        params_type : typing.Optional[GetEndpointInpaintGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation, e.g. 'runwayml/stable-diffusion-inpainting'.

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointInpaintGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_endpoint_inpaint_get(
            prompt="prompt",
            initial_image="initial_image",
            mask="mask",
        )
        """
        _response = self._raw_client.get_endpoint_inpaint_get(
            prompt=prompt,
            initial_image=initial_image,
            mask=mask,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            request_options=request_options,
        )
        return _response.data

    def create_task_task_post(
        self, *, request: CreateTaskTaskPostRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        request : CreateTaskTaskPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import CreateTaskTaskPostRequest_Txt2Img, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_task_task_post(
            request=CreateTaskTaskPostRequest_Txt2Img(
                prompt="prompt",
            ),
        )
        """
        _response = self._raw_client.create_task_task_post(request=request, request_options=request_options)
        return _response.data

    def poll_task_status_task_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PollTaskStatusTaskTaskIdGetResponse:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PollTaskStatusTaskTaskIdGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.poll_task_status_task_task_id_get(
            task_id="task_id",
        )
        """
        _response = self._raw_client.poll_task_status_task_task_id_get(task_id, request_options=request_options)
        return _response.data

    def delete_task_task_task_id_delete(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Any]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_task_task_task_id_delete(
            task_id="task_id",
        )
        """
        _response = self._raw_client.delete_task_task_task_id_delete(task_id, request_options=request_options)
        return _response.data

    def login_access_token_token_post(
        self,
        *,
        password: str,
        username: str,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthToken:
        """
        Parameters
        ----------
        password : str

        username : str

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        grant_type : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthToken
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.login_access_token_token_post(
            password="password",
            username="username",
        )
        """
        _response = self._raw_client.login_access_token_token_post(
            password=password,
            username=username,
            client_id=client_id,
            client_secret=client_secret,
            grant_type=grant_type,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    def public_access_token_token_all_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthToken:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthToken
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.public_access_token_token_all_post()
        """
        _response = self._raw_client.public_access_token_token_all_post(request_options=request_options)
        return _response.data

    def get_endpoint_txt2img_get(
        self,
        *,
        prompt: str,
        params_type: typing.Optional[GetEndpointTxt2ImgGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointTxt2ImgGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        width: typing.Optional[int] = None,
        height: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        params_type : typing.Optional[GetEndpointTxt2ImgGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/').

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointTxt2ImgGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        width : typing.Optional[int]
            The pixel width of the generated image.

        height : typing.Optional[int]
            The pixel height of the generated image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_endpoint_txt2img_get(
            prompt="prompt",
        )
        """
        _response = self._raw_client.get_endpoint_txt2img_get(
            prompt=prompt,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            width=width,
            height=height,
            request_options=request_options,
        )
        return _response.data

    def signup_user_username_post(
        self, username: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserBase:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserBase
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.signup_user_username_post(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.signup_user_username_post(
            username, password=password, request_options=request_options
        )
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def post_blob_blob_post(
        self, *, blob_data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        blob_data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_blob_blob_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_blob_blob_post(blob_data=blob_data, request_options=request_options)
        return _response.data

    async def get_endpoint_img2img_get(
        self,
        *,
        prompt: str,
        initial_image: str,
        params_type: typing.Optional[GetEndpointImg2ImgGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointImg2ImgGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        strength: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        initial_image : str
            The image to use as input for image generation. The image must have a width and height divisible by 8.

        params_type : typing.Optional[GetEndpointImg2ImgGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/').

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointImg2ImgGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        strength : typing.Optional[float]
            Conceptually, indicates how much to transform the image. The image will be used as a starting point, adding more noise to it the larger the `strength`. The number of denoising steps depends on the amount of noise initially added. When `strength` is 1, it becomes pure noise, and the denoising process will run for the full number of iterations specified in `steps`. A value of 1, therefore, works like Txt2Img, essentially ignoring the reference image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_endpoint_img2img_get(
                prompt="prompt",
                initial_image="initial_image",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_endpoint_img2img_get(
            prompt=prompt,
            initial_image=initial_image,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            strength=strength,
            request_options=request_options,
        )
        return _response.data

    async def get_endpoint_inpaint_get(
        self,
        *,
        prompt: str,
        initial_image: str,
        mask: str,
        params_type: typing.Optional[GetEndpointInpaintGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointInpaintGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        initial_image : str
            The image to use as input for image generation. It must have a width and height divisible by 8.

        mask : str
            The mask to use for image generation. It must have the same width and height as the initial image. It will be converted to a black-and-white image, wherein white indicates the area to be inpainted.

        params_type : typing.Optional[GetEndpointInpaintGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation, e.g. 'runwayml/stable-diffusion-inpainting'.

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointInpaintGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_endpoint_inpaint_get(
                prompt="prompt",
                initial_image="initial_image",
                mask="mask",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_endpoint_inpaint_get(
            prompt=prompt,
            initial_image=initial_image,
            mask=mask,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            request_options=request_options,
        )
        return _response.data

    async def create_task_task_post(
        self, *, request: CreateTaskTaskPostRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        request : CreateTaskTaskPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateTaskTaskPostRequest_Txt2Img

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_task_task_post(
                request=CreateTaskTaskPostRequest_Txt2Img(
                    prompt="prompt",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_task_task_post(request=request, request_options=request_options)
        return _response.data

    async def poll_task_status_task_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PollTaskStatusTaskTaskIdGetResponse:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PollTaskStatusTaskTaskIdGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.poll_task_status_task_task_id_get(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.poll_task_status_task_task_id_get(task_id, request_options=request_options)
        return _response.data

    async def delete_task_task_task_id_delete(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Any]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_task_task_task_id_delete(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task_task_task_id_delete(task_id, request_options=request_options)
        return _response.data

    async def login_access_token_token_post(
        self,
        *,
        password: str,
        username: str,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthToken:
        """
        Parameters
        ----------
        password : str

        username : str

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        grant_type : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthToken
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.login_access_token_token_post(
                password="password",
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login_access_token_token_post(
            password=password,
            username=username,
            client_id=client_id,
            client_secret=client_secret,
            grant_type=grant_type,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    async def public_access_token_token_all_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthToken:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthToken
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.public_access_token_token_all_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.public_access_token_token_all_post(request_options=request_options)
        return _response.data

    async def get_endpoint_txt2img_get(
        self,
        *,
        prompt: str,
        params_type: typing.Optional[GetEndpointTxt2ImgGetRequestParamsType] = None,
        model: typing.Optional[str] = None,
        negative_prompt: typing.Optional[str] = None,
        steps: typing.Optional[int] = None,
        guidance: typing.Optional[float] = None,
        scheduler: typing.Optional[GetEndpointTxt2ImgGetRequestScheduler] = None,
        safety_filter: typing.Optional[bool] = None,
        seed: typing.Optional[int] = None,
        width: typing.Optional[int] = None,
        height: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        prompt : str
            The prompt to guide image generation.

        params_type : typing.Optional[GetEndpointTxt2ImgGetRequestParamsType]

        model : typing.Optional[str]
            The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/').

        negative_prompt : typing.Optional[str]
            The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).

        steps : typing.Optional[int]
            The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.

        guidance : typing.Optional[float]
            Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).

        scheduler : typing.Optional[GetEndpointTxt2ImgGetRequestScheduler]
            The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.

        safety_filter : typing.Optional[bool]
            Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254

        seed : typing.Optional[int]
            The randomness seed to use for image generation. If not set, a random seed is used.

        width : typing.Optional[int]
            The pixel width of the generated image.

        height : typing.Optional[int]
            The pixel height of the generated image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_endpoint_txt2img_get(
                prompt="prompt",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_endpoint_txt2img_get(
            prompt=prompt,
            params_type=params_type,
            model=model,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance=guidance,
            scheduler=scheduler,
            safety_filter=safety_filter,
            seed=seed,
            width=width,
            height=height,
            request_options=request_options,
        )
        return _response.data

    async def signup_user_username_post(
        self, username: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserBase:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserBase
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signup_user_username_post(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signup_user_username_post(
            username, password=password, request_options=request_options
        )
        return _response.data
