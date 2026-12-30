

import typing
from json.decoder import JSONDecodeError

from . import core
from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.not_found_error import NotFoundError
from .errors.unprocessable_entity_error import UnprocessableEntityError
from .types.auth_token import AuthToken
from .types.create_task_task_post_request import CreateTaskTaskPostRequest
from .types.get_endpoint_img2img_get_request_params_type import GetEndpointImg2ImgGetRequestParamsType
from .types.get_endpoint_img2img_get_request_scheduler import GetEndpointImg2ImgGetRequestScheduler
from .types.get_endpoint_inpaint_get_request_params_type import GetEndpointInpaintGetRequestParamsType
from .types.get_endpoint_inpaint_get_request_scheduler import GetEndpointInpaintGetRequestScheduler
from .types.get_endpoint_txt2img_get_request_params_type import GetEndpointTxt2ImgGetRequestParamsType
from .types.get_endpoint_txt2img_get_request_scheduler import GetEndpointTxt2ImgGetRequestScheduler
from .types.http_validation_error import HttpValidationError
from .types.poll_task_status_task_task_id_get_response import PollTaskStatusTaskTaskIdGetResponse
from .types.user_base import UserBase
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def post_blob_blob_post(
        self, *, blob_data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        blob_data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "blob",
            method="POST",
            data={},
            files={
                "blob_data": blob_data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "img2img",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "initial_image": initial_image,
                "strength": strength,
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "inpaint",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "initial_image": initial_image,
                "mask": mask,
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

    def create_task_task_post(
        self, *, request: CreateTaskTaskPostRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        request : CreateTaskTaskPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "task",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateTaskTaskPostRequest, direction="write"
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
                    str,
                    parse_obj_as(
                        type_=str,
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

    def poll_task_status_task_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PollTaskStatusTaskTaskIdGetResponse]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PollTaskStatusTaskTaskIdGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PollTaskStatusTaskTaskIdGetResponse,
                    parse_obj_as(
                        type_=PollTaskStatusTaskTaskIdGetResponse,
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

    def delete_task_task_task_id_delete(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[typing.Any]]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task/{encode_path_param(task_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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
    ) -> HttpResponse[AuthToken]:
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
        HttpResponse[AuthToken]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "token",
            method="POST",
            data={
                "client_id": client_id,
                "client_secret": client_secret,
                "grant_type": grant_type,
                "password": password,
                "scope": scope,
                "username": username,
            },
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthToken,
                    parse_obj_as(
                        type_=AuthToken,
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

    def public_access_token_token_all_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AuthToken]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AuthToken]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "token/all",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthToken,
                    parse_obj_as(
                        type_=AuthToken,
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "txt2img",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "width": width,
                "height": height,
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

    def signup_user_username_post(
        self, username: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserBase]:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserBase]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"user/{encode_path_param(username)}",
            method="POST",
            params={
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserBase,
                    parse_obj_as(
                        type_=UserBase,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def post_blob_blob_post(
        self, *, blob_data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        blob_data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "blob",
            method="POST",
            data={},
            files={
                "blob_data": blob_data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "img2img",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "initial_image": initial_image,
                "strength": strength,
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "inpaint",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "initial_image": initial_image,
                "mask": mask,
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

    async def create_task_task_post(
        self, *, request: CreateTaskTaskPostRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        request : CreateTaskTaskPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateTaskTaskPostRequest, direction="write"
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
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def poll_task_status_task_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PollTaskStatusTaskTaskIdGetResponse]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PollTaskStatusTaskTaskIdGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PollTaskStatusTaskTaskIdGetResponse,
                    parse_obj_as(
                        type_=PollTaskStatusTaskTaskIdGetResponse,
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

    async def delete_task_task_task_id_delete(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[typing.Any]]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task/{encode_path_param(task_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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
    ) -> AsyncHttpResponse[AuthToken]:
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
        AsyncHttpResponse[AuthToken]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "token",
            method="POST",
            data={
                "client_id": client_id,
                "client_secret": client_secret,
                "grant_type": grant_type,
                "password": password,
                "scope": scope,
                "username": username,
            },
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthToken,
                    parse_obj_as(
                        type_=AuthToken,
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

    async def public_access_token_token_all_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AuthToken]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AuthToken]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "token/all",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthToken,
                    parse_obj_as(
                        type_=AuthToken,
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "txt2img",
            method="GET",
            params={
                "params_type": params_type,
                "model": model,
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "steps": steps,
                "guidance": guidance,
                "scheduler": scheduler,
                "safety_filter": safety_filter,
                "seed": seed,
                "width": width,
                "height": height,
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

    async def signup_user_username_post(
        self, username: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserBase]:
        """
        Parameters
        ----------
        username : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserBase]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"user/{encode_path_param(username)}",
            method="POST",
            params={
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserBase,
                    parse_obj_as(
                        type_=UserBase,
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
