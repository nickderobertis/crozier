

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
from .errors.unprocessable_entity_error import UnprocessableEntityError
from .types.audio2 import Audio2
from .types.batch_completions_job import BatchCompletionsJob
from .types.batch_completions_model_config import BatchCompletionsModelConfig
from .types.batch_job_serialization_format import BatchJobSerializationFormat
from .types.callback_auth import CallbackAuth
from .types.cancel_batch_completions_v2response import CancelBatchCompletionsV2Response
from .types.cancel_fine_tune_response import CancelFineTuneResponse
from .types.chat_completion_functions import ChatCompletionFunctions
from .types.chat_completion_request_message import ChatCompletionRequestMessage
from .types.chat_completion_stream_options import ChatCompletionStreamOptions
from .types.chat_completion_tool import ChatCompletionTool
from .types.chat_completion_tool_choice_option import ChatCompletionToolChoiceOption
from .types.chat_completion_v2chat_completions_post_response import ChatCompletionV2ChatCompletionsPostResponse
from .types.chat_completion_v2request_function_call import ChatCompletionV2RequestFunctionCall
from .types.chat_completion_v2request_response_format import ChatCompletionV2RequestResponseFormat
from .types.completion_stream_v1response import CompletionStreamV1Response
from .types.completion_sync_v1response import CompletionSyncV1Response
from .types.completion_v2completions_post_response import CompletionV2CompletionsPostResponse
from .types.completion_v2request_prompt import CompletionV2RequestPrompt
from .types.completion_v2request_response_format import CompletionV2RequestResponseFormat
from .types.create_async_task_v1response import CreateAsyncTaskV1Response
from .types.create_batch_completions_v1model_config import CreateBatchCompletionsV1ModelConfig
from .types.create_batch_completions_v1request_content import CreateBatchCompletionsV1RequestContent
from .types.create_batch_completions_v1request_cpus import CreateBatchCompletionsV1RequestCpus
from .types.create_batch_completions_v1request_memory import CreateBatchCompletionsV1RequestMemory
from .types.create_batch_completions_v1request_storage import CreateBatchCompletionsV1RequestStorage
from .types.create_batch_completions_v1response import CreateBatchCompletionsV1Response
from .types.create_batch_completions_v2request_content import CreateBatchCompletionsV2RequestContent
from .types.create_batch_completions_v2request_cpus import CreateBatchCompletionsV2RequestCpus
from .types.create_batch_completions_v2request_memory import CreateBatchCompletionsV2RequestMemory
from .types.create_batch_completions_v2request_storage import CreateBatchCompletionsV2RequestStorage
from .types.create_batch_job_resource_requests import CreateBatchJobResourceRequests
from .types.create_batch_job_v1response import CreateBatchJobV1Response
from .types.create_docker_image_batch_job_bundle_v1response import CreateDockerImageBatchJobBundleV1Response
from .types.create_docker_image_batch_job_resource_requests import CreateDockerImageBatchJobResourceRequests
from .types.create_docker_image_batch_job_v1response import CreateDockerImageBatchJobV1Response
from .types.create_fine_tune_request_hyperparameters_value import CreateFineTuneRequestHyperparametersValue
from .types.create_fine_tune_response import CreateFineTuneResponse
from .types.create_llm_model_endpoint_v1request import CreateLlmModelEndpointV1Request
from .types.create_llm_model_endpoint_v1response import CreateLlmModelEndpointV1Response
from .types.create_model_bundle_v1response import CreateModelBundleV1Response
from .types.create_model_bundle_v2request_flavor import CreateModelBundleV2RequestFlavor
from .types.create_model_bundle_v2response import CreateModelBundleV2Response
from .types.create_model_endpoint_v1request_cpus import CreateModelEndpointV1RequestCpus
from .types.create_model_endpoint_v1request_memory import CreateModelEndpointV1RequestMemory
from .types.create_model_endpoint_v1request_storage import CreateModelEndpointV1RequestStorage
from .types.create_model_endpoint_v1response import CreateModelEndpointV1Response
from .types.create_trigger_v1response import CreateTriggerV1Response
from .types.delete_file_response import DeleteFileResponse
from .types.delete_llm_endpoint_response import DeleteLlmEndpointResponse
from .types.delete_model_endpoint_v1response import DeleteModelEndpointV1Response
from .types.delete_trigger_v1response import DeleteTriggerV1Response
from .types.docker_image_batch_job_bundle_v1response import DockerImageBatchJobBundleV1Response
from .types.get_async_task_v1response import GetAsyncTaskV1Response
from .types.get_batch_completion_v2response import GetBatchCompletionV2Response
from .types.get_batch_job_v1response import GetBatchJobV1Response
from .types.get_docker_image_batch_job_v1response import GetDockerImageBatchJobV1Response
from .types.get_file_content_response import GetFileContentResponse
from .types.get_file_response import GetFileResponse
from .types.get_fine_tune_events_response import GetFineTuneEventsResponse
from .types.get_fine_tune_response import GetFineTuneResponse
from .types.get_llm_model_endpoint_v1response import GetLlmModelEndpointV1Response
from .types.get_model_endpoint_v1response import GetModelEndpointV1Response
from .types.get_trigger_v1response import GetTriggerV1Response
from .types.gpu_type import GpuType
from .types.http_validation_error import HttpValidationError
from .types.list_docker_image_batch_job_bundle_v1response import ListDockerImageBatchJobBundleV1Response
from .types.list_docker_image_batch_jobs_v1response import ListDockerImageBatchJobsV1Response
from .types.list_files_response import ListFilesResponse
from .types.list_fine_tunes_response import ListFineTunesResponse
from .types.list_llm_model_endpoints_v1response import ListLlmModelEndpointsV1Response
from .types.list_model_bundles_v1response import ListModelBundlesV1Response
from .types.list_model_bundles_v2response import ListModelBundlesV2Response
from .types.list_model_endpoints_v1response import ListModelEndpointsV1Response
from .types.list_triggers_v1response import ListTriggersV1Response
from .types.metadata import Metadata
from .types.model_bundle_environment_params import ModelBundleEnvironmentParams
from .types.model_bundle_order_by import ModelBundleOrderBy
from .types.model_bundle_packaging_type import ModelBundlePackagingType
from .types.model_bundle_v1response import ModelBundleV1Response
from .types.model_bundle_v2response import ModelBundleV2Response
from .types.model_download_response import ModelDownloadResponse
from .types.model_endpoint_order_by import ModelEndpointOrderBy
from .types.model_endpoint_type import ModelEndpointType
from .types.parallel_tool_calls import ParallelToolCalls
from .types.prediction_content import PredictionContent
from .types.reasoning_effort import ReasoningEffort
from .types.request_schema import RequestSchema
from .types.response_modalities import ResponseModalities
from .types.restart_model_endpoint_v1response import RestartModelEndpointV1Response
from .types.service_tier import ServiceTier
from .types.stop_configuration import StopConfiguration
from .types.sync_endpoint_predict_v1response import SyncEndpointPredictV1Response
from .types.tool_config import ToolConfig
from .types.update_batch_completions_v2response import UpdateBatchCompletionsV2Response
from .types.update_batch_job_v1response import UpdateBatchJobV1Response
from .types.update_docker_image_batch_job_v1response import UpdateDockerImageBatchJobV1Response
from .types.update_llm_model_endpoint_v1request import UpdateLlmModelEndpointV1Request
from .types.update_llm_model_endpoint_v1response import UpdateLlmModelEndpointV1Response
from .types.update_model_endpoint_v1request_cpus import UpdateModelEndpointV1RequestCpus
from .types.update_model_endpoint_v1request_memory import UpdateModelEndpointV1RequestMemory
from .types.update_model_endpoint_v1request_storage import UpdateModelEndpointV1RequestStorage
from .types.update_model_endpoint_v1response import UpdateModelEndpointV1Response
from .types.update_trigger_v1response import UpdateTriggerV1Response
from .types.upload_file_response import UploadFileResponse
from .types.web_search_options import WebSearchOptions
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_batch_job_v1batch_jobs_post(
        self,
        *,
        model_bundle_id: str,
        input_path: str,
        serialization_format: BatchJobSerializationFormat,
        labels: typing.Dict[str, str],
        resource_requests: CreateBatchJobResourceRequests,
        timeout_seconds: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateBatchJobV1Response]:
        """
        Runs a batch job.

        Parameters
        ----------
        model_bundle_id : str

        input_path : str

        serialization_format : BatchJobSerializationFormat

        labels : typing.Dict[str, str]

        resource_requests : CreateBatchJobResourceRequests

        timeout_seconds : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/batch-jobs",
            method="POST",
            json={
                "model_bundle_id": model_bundle_id,
                "input_path": input_path,
                "serialization_format": serialization_format,
                "labels": labels,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateBatchJobResourceRequests, direction="write"
                ),
                "timeout_seconds": timeout_seconds,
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
                    CreateBatchJobV1Response,
                    parse_obj_as(
                        type_=CreateBatchJobV1Response,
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

    def get_batch_job_v1batch_jobs_batch_job_id_get(
        self, batch_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetBatchJobV1Response]:
        """
        Gets a batch job.

        Parameters
        ----------
        batch_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batch-jobs/{encode_path_param(batch_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBatchJobV1Response,
                    parse_obj_as(
                        type_=GetBatchJobV1Response,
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

    def update_batch_job_v1batch_jobs_batch_job_id_put(
        self, batch_job_id: str, *, cancel: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UpdateBatchJobV1Response]:
        """
        Updates a batch job.

        Parameters
        ----------
        batch_job_id : str

        cancel : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batch-jobs/{encode_path_param(batch_job_id)}",
            method="PUT",
            json={
                "cancel": cancel,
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
                    UpdateBatchJobV1Response,
                    parse_obj_as(
                        type_=UpdateBatchJobV1Response,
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

    def list_docker_image_batch_jobs_v1docker_image_batch_jobs_get(
        self, *, trigger_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListDockerImageBatchJobsV1Response]:
        """
        Lists docker image batch jobs spawned by trigger with given ID

        Parameters
        ----------
        trigger_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListDockerImageBatchJobsV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-jobs",
            method="GET",
            params={
                "trigger_id": trigger_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDockerImageBatchJobsV1Response,
                    parse_obj_as(
                        type_=ListDockerImageBatchJobsV1Response,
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

    def create_docker_image_batch_job_v1docker_image_batch_jobs_post(
        self,
        *,
        labels: typing.Dict[str, str],
        docker_image_batch_job_bundle_name: typing.Optional[str] = OMIT,
        docker_image_batch_job_bundle_id: typing.Optional[str] = OMIT,
        job_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resource_requests: typing.Optional[CreateDockerImageBatchJobResourceRequests] = OMIT,
        override_job_max_runtime_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        labels : typing.Dict[str, str]

        docker_image_batch_job_bundle_name : typing.Optional[str]

        docker_image_batch_job_bundle_id : typing.Optional[str]

        job_config : typing.Optional[typing.Dict[str, typing.Any]]

        resource_requests : typing.Optional[CreateDockerImageBatchJobResourceRequests]

        override_job_max_runtime_s : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-jobs",
            method="POST",
            json={
                "docker_image_batch_job_bundle_name": docker_image_batch_job_bundle_name,
                "docker_image_batch_job_bundle_id": docker_image_batch_job_bundle_id,
                "job_config": job_config,
                "labels": labels,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateDockerImageBatchJobResourceRequests, direction="write"
                ),
                "override_job_max_runtime_s": override_job_max_runtime_s,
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
                    CreateDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=CreateDockerImageBatchJobV1Response,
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

    def get_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_get(
        self, batch_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        batch_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-jobs/{encode_path_param(batch_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=GetDockerImageBatchJobV1Response,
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

    def update_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_put(
        self, batch_job_id: str, *, cancel: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UpdateDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        batch_job_id : str

        cancel : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-jobs/{encode_path_param(batch_job_id)}",
            method="PUT",
            json={
                "cancel": cancel,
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
                    UpdateDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=UpdateDockerImageBatchJobV1Response,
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

    def create_async_inference_task_v1async_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAsyncTaskV1Response]:
        """
        Runs an async inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateAsyncTaskV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/async-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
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
                    CreateAsyncTaskV1Response,
                    parse_obj_as(
                        type_=CreateAsyncTaskV1Response,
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

    def get_async_inference_task_v1async_tasks_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetAsyncTaskV1Response]:
        """
        Gets the status of an async inference task.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAsyncTaskV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/async-tasks/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAsyncTaskV1Response,
                    parse_obj_as(
                        type_=GetAsyncTaskV1Response,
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

    def create_sync_inference_task_v1sync_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        timeout_seconds: typing.Optional[float] = OMIT,
        num_retries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SyncEndpointPredictV1Response]:
        """
        Runs a sync inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        timeout_seconds : typing.Optional[float]

        num_retries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SyncEndpointPredictV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/sync-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
                "timeout_seconds": timeout_seconds,
                "num_retries": num_retries,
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
                    SyncEndpointPredictV1Response,
                    parse_obj_as(
                        type_=SyncEndpointPredictV1Response,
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

    def create_streaming_inference_task_v1streaming_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        timeout_seconds: typing.Optional[float] = OMIT,
        num_retries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        Runs a streaming inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        timeout_seconds : typing.Optional[float]

        num_retries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/streaming-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
                "timeout_seconds": timeout_seconds,
                "num_retries": num_retries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def list_model_bundles_v1model_bundles_get(
        self,
        *,
        model_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListModelBundlesV1Response]:
        """
        Lists the ModelBundles owned by the current owner.

        Parameters
        ----------
        model_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListModelBundlesV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-bundles",
            method="GET",
            params={
                "model_name": model_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelBundlesV1Response,
                    parse_obj_as(
                        type_=ListModelBundlesV1Response,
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

    def create_model_bundle_v1model_bundles_post(
        self,
        *,
        name: str,
        location: str,
        requirements: typing.Sequence[str],
        env_params: ModelBundleEnvironmentParams,
        packaging_type: ModelBundlePackagingType,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema_location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateModelBundleV1Response]:
        """
        Creates a ModelBundle for the current user.

        Parameters
        ----------
        name : str

        location : str

        requirements : typing.Sequence[str]

        env_params : ModelBundleEnvironmentParams

        packaging_type : ModelBundlePackagingType

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        app_config : typing.Optional[typing.Dict[str, typing.Any]]

        schema_location : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateModelBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-bundles",
            method="POST",
            json={
                "name": name,
                "location": location,
                "requirements": requirements,
                "env_params": convert_and_respect_annotation_metadata(
                    object_=env_params, annotation=ModelBundleEnvironmentParams, direction="write"
                ),
                "packaging_type": packaging_type,
                "metadata": metadata,
                "app_config": app_config,
                "schema_location": schema_location,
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
                    CreateModelBundleV1Response,
                    parse_obj_as(
                        type_=CreateModelBundleV1Response,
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

    def clone_model_bundle_with_changes_v1model_bundles_clone_with_changes_post(
        self,
        *,
        original_model_bundle_id: str,
        new_app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateModelBundleV1Response]:
        """
        Creates a ModelBundle by cloning an existing one and then applying changes on top.

        Parameters
        ----------
        original_model_bundle_id : str

        new_app_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateModelBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-bundles/clone-with-changes",
            method="POST",
            json={
                "original_model_bundle_id": original_model_bundle_id,
                "new_app_config": new_app_config,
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
                    CreateModelBundleV1Response,
                    parse_obj_as(
                        type_=CreateModelBundleV1Response,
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

    def get_latest_model_bundle_v1model_bundles_latest_get(
        self, *, model_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelBundleV1Response]:
        """
        Gets the latest Model Bundle with the given name owned by the current owner.

        Parameters
        ----------
        model_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-bundles/latest",
            method="GET",
            params={
                "model_name": model_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV1Response,
                    parse_obj_as(
                        type_=ModelBundleV1Response,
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

    def get_model_bundle_v1model_bundles_model_bundle_id_get(
        self, model_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelBundleV1Response]:
        """
        Gets the details for a given ModelBundle owned by the current owner.

        Parameters
        ----------
        model_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/model-bundles/{encode_path_param(model_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV1Response,
                    parse_obj_as(
                        type_=ModelBundleV1Response,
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

    def list_model_bundles_v2model_bundles_get(
        self,
        *,
        model_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListModelBundlesV2Response]:
        """
        Lists the ModelBundles owned by the current owner.

        Parameters
        ----------
        model_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListModelBundlesV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/model-bundles",
            method="GET",
            params={
                "model_name": model_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelBundlesV2Response,
                    parse_obj_as(
                        type_=ListModelBundlesV2Response,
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

    def create_model_bundle_v2model_bundles_post(
        self,
        *,
        name: str,
        schema_location: str,
        flavor: CreateModelBundleV2RequestFlavor,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateModelBundleV2Response]:
        """
        Creates a ModelBundle for the current user.

        Parameters
        ----------
        name : str

        schema_location : str

        flavor : CreateModelBundleV2RequestFlavor

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateModelBundleV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/model-bundles",
            method="POST",
            json={
                "name": name,
                "metadata": metadata,
                "schema_location": schema_location,
                "flavor": convert_and_respect_annotation_metadata(
                    object_=flavor, annotation=CreateModelBundleV2RequestFlavor, direction="write"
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
                    CreateModelBundleV2Response,
                    parse_obj_as(
                        type_=CreateModelBundleV2Response,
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

    def clone_model_bundle_with_changes_v2model_bundles_clone_with_changes_post(
        self,
        *,
        original_model_bundle_id: str,
        new_app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateModelBundleV2Response]:
        """
        Creates a ModelBundle by cloning an existing one and then applying changes on top.

        Parameters
        ----------
        original_model_bundle_id : str

        new_app_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateModelBundleV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/model-bundles/clone-with-changes",
            method="POST",
            json={
                "original_model_bundle_id": original_model_bundle_id,
                "new_app_config": new_app_config,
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
                    CreateModelBundleV2Response,
                    parse_obj_as(
                        type_=CreateModelBundleV2Response,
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

    def get_latest_model_bundle_v2model_bundles_latest_get(
        self, *, model_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelBundleV2Response]:
        """
        Gets the latest Model Bundle with the given name owned by the current owner.

        Parameters
        ----------
        model_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelBundleV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/model-bundles/latest",
            method="GET",
            params={
                "model_name": model_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV2Response,
                    parse_obj_as(
                        type_=ModelBundleV2Response,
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

    def get_model_bundle_v2model_bundles_model_bundle_id_get(
        self, model_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelBundleV2Response]:
        """
        Gets the details for a given ModelBundle owned by the current owner.

        Parameters
        ----------
        model_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelBundleV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/model-bundles/{encode_path_param(model_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV2Response,
                    parse_obj_as(
                        type_=ModelBundleV2Response,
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

    def list_model_endpoints_v1model_endpoints_get(
        self,
        *,
        name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelEndpointOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListModelEndpointsV1Response]:
        """
        Lists the Models owned by the current owner.

        Parameters
        ----------
        name : typing.Optional[str]

        order_by : typing.Optional[ModelEndpointOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListModelEndpointsV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-endpoints",
            method="GET",
            params={
                "name": name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelEndpointsV1Response,
                    parse_obj_as(
                        type_=ListModelEndpointsV1Response,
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

    def create_model_endpoint_v1model_endpoints_post(
        self,
        *,
        name: str,
        model_bundle_id: str,
        endpoint_type: ModelEndpointType,
        metadata: typing.Dict[str, typing.Any],
        cpus: CreateModelEndpointV1RequestCpus,
        gpus: int,
        memory: CreateModelEndpointV1RequestMemory,
        storage: CreateModelEndpointV1RequestStorage,
        min_workers: int,
        max_workers: int,
        per_worker: int,
        labels: typing.Dict[str, str],
        post_inference_hooks: typing.Optional[typing.Sequence[str]] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        optimize_costs: typing.Optional[bool] = OMIT,
        concurrent_requests_per_worker: typing.Optional[int] = OMIT,
        forwarder_max_concurrency: typing.Optional[int] = OMIT,
        prewarm: typing.Optional[bool] = OMIT,
        high_priority: typing.Optional[bool] = OMIT,
        billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_callback_url: typing.Optional[str] = OMIT,
        default_callback_auth: typing.Optional[CallbackAuth] = OMIT,
        public_inference: typing.Optional[bool] = OMIT,
        queue_message_timeout_seconds: typing.Optional[int] = OMIT,
        task_expires_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateModelEndpointV1Response]:
        """
        Creates a Model for the current user.

        Parameters
        ----------
        name : str

        model_bundle_id : str

        endpoint_type : ModelEndpointType

        metadata : typing.Dict[str, typing.Any]

        cpus : CreateModelEndpointV1RequestCpus

        gpus : int

        memory : CreateModelEndpointV1RequestMemory

        storage : CreateModelEndpointV1RequestStorage

        min_workers : int

        max_workers : int

        per_worker : int

        labels : typing.Dict[str, str]

        post_inference_hooks : typing.Optional[typing.Sequence[str]]

        gpu_type : typing.Optional[GpuType]

        nodes_per_worker : typing.Optional[int]

        optimize_costs : typing.Optional[bool]

        concurrent_requests_per_worker : typing.Optional[int]

        forwarder_max_concurrency : typing.Optional[int]
            Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.

        prewarm : typing.Optional[bool]

        high_priority : typing.Optional[bool]

        billing_tags : typing.Optional[typing.Dict[str, typing.Any]]

        default_callback_url : typing.Optional[str]

        default_callback_auth : typing.Optional[CallbackAuth]

        public_inference : typing.Optional[bool]

        queue_message_timeout_seconds : typing.Optional[int]
            For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.

        task_expires_seconds : typing.Optional[int]
            For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-endpoints",
            method="POST",
            json={
                "name": name,
                "model_bundle_id": model_bundle_id,
                "endpoint_type": endpoint_type,
                "metadata": metadata,
                "post_inference_hooks": post_inference_hooks,
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=CreateModelEndpointV1RequestCpus, direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=CreateModelEndpointV1RequestMemory, direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=CreateModelEndpointV1RequestStorage, direction="write"
                ),
                "nodes_per_worker": nodes_per_worker,
                "optimize_costs": optimize_costs,
                "min_workers": min_workers,
                "max_workers": max_workers,
                "per_worker": per_worker,
                "concurrent_requests_per_worker": concurrent_requests_per_worker,
                "forwarder_max_concurrency": forwarder_max_concurrency,
                "labels": labels,
                "prewarm": prewarm,
                "high_priority": high_priority,
                "billing_tags": billing_tags,
                "default_callback_url": default_callback_url,
                "default_callback_auth": convert_and_respect_annotation_metadata(
                    object_=default_callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "public_inference": public_inference,
                "queue_message_timeout_seconds": queue_message_timeout_seconds,
                "task_expires_seconds": task_expires_seconds,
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
                    CreateModelEndpointV1Response,
                    parse_obj_as(
                        type_=CreateModelEndpointV1Response,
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

    def get_model_endpoint_v1model_endpoints_model_endpoint_id_get(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetModelEndpointV1Response]:
        """
        Describe the Model endpoint with given ID.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetModelEndpointV1Response,
                    parse_obj_as(
                        type_=GetModelEndpointV1Response,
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

    def update_model_endpoint_v1model_endpoints_model_endpoint_id_put(
        self,
        model_endpoint_id: str,
        *,
        model_bundle_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        post_inference_hooks: typing.Optional[typing.Sequence[str]] = OMIT,
        cpus: typing.Optional[UpdateModelEndpointV1RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[UpdateModelEndpointV1RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[UpdateModelEndpointV1RequestStorage] = OMIT,
        optimize_costs: typing.Optional[bool] = OMIT,
        min_workers: typing.Optional[int] = OMIT,
        max_workers: typing.Optional[int] = OMIT,
        per_worker: typing.Optional[int] = OMIT,
        concurrent_requests_per_worker: typing.Optional[int] = OMIT,
        forwarder_max_concurrency: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        prewarm: typing.Optional[bool] = OMIT,
        high_priority: typing.Optional[bool] = OMIT,
        billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_callback_url: typing.Optional[str] = OMIT,
        default_callback_auth: typing.Optional[CallbackAuth] = OMIT,
        public_inference: typing.Optional[bool] = OMIT,
        queue_message_timeout_seconds: typing.Optional[int] = OMIT,
        task_expires_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateModelEndpointV1Response]:
        """
        Updates the Model endpoint.

        Parameters
        ----------
        model_endpoint_id : str

        model_bundle_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        post_inference_hooks : typing.Optional[typing.Sequence[str]]

        cpus : typing.Optional[UpdateModelEndpointV1RequestCpus]

        gpus : typing.Optional[int]

        memory : typing.Optional[UpdateModelEndpointV1RequestMemory]

        gpu_type : typing.Optional[GpuType]

        storage : typing.Optional[UpdateModelEndpointV1RequestStorage]

        optimize_costs : typing.Optional[bool]

        min_workers : typing.Optional[int]

        max_workers : typing.Optional[int]

        per_worker : typing.Optional[int]

        concurrent_requests_per_worker : typing.Optional[int]

        forwarder_max_concurrency : typing.Optional[int]
            Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.

        labels : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        prewarm : typing.Optional[bool]

        high_priority : typing.Optional[bool]

        billing_tags : typing.Optional[typing.Dict[str, typing.Any]]

        default_callback_url : typing.Optional[str]

        default_callback_auth : typing.Optional[CallbackAuth]

        public_inference : typing.Optional[bool]

        queue_message_timeout_seconds : typing.Optional[int]
            For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.

        task_expires_seconds : typing.Optional[int]
            For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="PUT",
            json={
                "model_bundle_id": model_bundle_id,
                "metadata": metadata,
                "post_inference_hooks": post_inference_hooks,
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[UpdateModelEndpointV1RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[UpdateModelEndpointV1RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=typing.Optional[UpdateModelEndpointV1RequestStorage], direction="write"
                ),
                "optimize_costs": optimize_costs,
                "min_workers": min_workers,
                "max_workers": max_workers,
                "per_worker": per_worker,
                "concurrent_requests_per_worker": concurrent_requests_per_worker,
                "forwarder_max_concurrency": forwarder_max_concurrency,
                "labels": labels,
                "prewarm": prewarm,
                "high_priority": high_priority,
                "billing_tags": billing_tags,
                "default_callback_url": default_callback_url,
                "default_callback_auth": convert_and_respect_annotation_metadata(
                    object_=default_callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "public_inference": public_inference,
                "queue_message_timeout_seconds": queue_message_timeout_seconds,
                "task_expires_seconds": task_expires_seconds,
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
                    UpdateModelEndpointV1Response,
                    parse_obj_as(
                        type_=UpdateModelEndpointV1Response,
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

    def delete_model_endpoint_v1model_endpoints_model_endpoint_id_delete(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteModelEndpointV1Response]:
        """
        Lists the Models owned by the current owner.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteModelEndpointV1Response,
                    parse_obj_as(
                        type_=DeleteModelEndpointV1Response,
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

    def restart_model_endpoint_v1model_endpoints_model_endpoint_id_restart_post(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RestartModelEndpointV1Response]:
        """
        Restarts the Model endpoint.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RestartModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}/restart",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestartModelEndpointV1Response,
                    parse_obj_as(
                        type_=RestartModelEndpointV1Response,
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

    def get_model_endpoints_schema_v1model_endpoints_schema_json_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Lists the schemas of the Model Endpoints owned by the current owner.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-endpoints-schema.json",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_model_endpoints_api_v1model_endpoints_api_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Shows the API of the Model Endpoints owned by the current owner.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/model-endpoints-api",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_docker_image_batch_job_model_bundles_v1docker_image_batch_job_bundles_get(
        self,
        *,
        bundle_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListDockerImageBatchJobBundleV1Response]:
        """
        Lists docker image batch job bundles owned by current owner

        Parameters
        ----------
        bundle_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListDockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles",
            method="GET",
            params={
                "bundle_name": bundle_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=ListDockerImageBatchJobBundleV1Response,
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

    def create_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_post(
        self,
        *,
        name: str,
        image_repository: str,
        image_tag: str,
        command: typing.Sequence[str],
        env: typing.Optional[typing.Dict[str, str]] = OMIT,
        mount_location: typing.Optional[str] = OMIT,
        resource_requests: typing.Optional[CreateDockerImageBatchJobResourceRequests] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateDockerImageBatchJobBundleV1Response]:
        """
        Creates a docker iamge batch job bundle

        Parameters
        ----------
        name : str

        image_repository : str

        image_tag : str

        command : typing.Sequence[str]

        env : typing.Optional[typing.Dict[str, str]]

        mount_location : typing.Optional[str]

        resource_requests : typing.Optional[CreateDockerImageBatchJobResourceRequests]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateDockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles",
            method="POST",
            json={
                "name": name,
                "image_repository": image_repository,
                "image_tag": image_tag,
                "command": command,
                "env": env,
                "mount_location": mount_location,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateDockerImageBatchJobResourceRequests, direction="write"
                ),
                "public": public,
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
                    CreateDockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=CreateDockerImageBatchJobBundleV1Response,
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

    def get_latest_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_latest_get(
        self, *, bundle_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DockerImageBatchJobBundleV1Response]:
        """
        Gets latest Docker Image Batch Job Bundle with given name owned by the current owner

        Parameters
        ----------
        bundle_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles/latest",
            method="GET",
            params={
                "bundle_name": bundle_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=DockerImageBatchJobBundleV1Response,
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

    def get_docker_image_batch_job_model_bundle_v1docker_image_batch_job_bundles_docker_image_batch_job_bundle_id_get(
        self, docker_image_batch_job_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DockerImageBatchJobBundleV1Response]:
        """
        Get details for a given DockerImageBatchJobBundle owned by the current owner

        Parameters
        ----------
        docker_image_batch_job_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-job-bundles/{encode_path_param(docker_image_batch_job_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=DockerImageBatchJobBundleV1Response,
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

    def list_model_endpoints_v1llm_model_endpoints_get(
        self,
        *,
        name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelEndpointOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListLlmModelEndpointsV1Response]:
        """
        Lists the LLM model endpoints owned by the current owner, plus all public_inference LLMs.

        Parameters
        ----------
        name : typing.Optional[str]

        order_by : typing.Optional[ModelEndpointOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListLlmModelEndpointsV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints",
            method="GET",
            params={
                "name": name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListLlmModelEndpointsV1Response,
                    parse_obj_as(
                        type_=ListLlmModelEndpointsV1Response,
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

    def create_model_endpoint_v1llm_model_endpoints_post(
        self, *, request: CreateLlmModelEndpointV1Request, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreateLlmModelEndpointV1Response]:
        """
        Parameters
        ----------
        request : CreateLlmModelEndpointV1Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateLlmModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateLlmModelEndpointV1Request, direction="write"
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
                    CreateLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=CreateLlmModelEndpointV1Response,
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

    def get_model_endpoint_v1llm_model_endpoints_model_endpoint_name_get(
        self, model_endpoint_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetLlmModelEndpointV1Response]:
        """
        Describe the LLM Model endpoint with given name.

        Parameters
        ----------
        model_endpoint_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetLlmModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=GetLlmModelEndpointV1Response,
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

    def update_model_endpoint_v1llm_model_endpoints_model_endpoint_name_put(
        self,
        model_endpoint_name: str,
        *,
        request: UpdateLlmModelEndpointV1Request,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateLlmModelEndpointV1Response]:
        """
        Updates an LLM endpoint for the current user.

        Parameters
        ----------
        model_endpoint_name : str

        request : UpdateLlmModelEndpointV1Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateLlmModelEndpointV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateLlmModelEndpointV1Request, direction="write"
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
                    UpdateLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=UpdateLlmModelEndpointV1Response,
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

    def delete_llm_model_endpoint_v1llm_model_endpoints_model_endpoint_name_delete(
        self, model_endpoint_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteLlmEndpointResponse]:
        """
        Parameters
        ----------
        model_endpoint_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteLlmEndpointResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteLlmEndpointResponse,
                    parse_obj_as(
                        type_=DeleteLlmEndpointResponse,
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

    def create_completion_sync_task_v1llm_completions_sync_post(
        self,
        *,
        model_endpoint_name: str,
        prompt: str,
        max_new_tokens: int,
        temperature: float,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        return_token_log_probs: typing.Optional[bool] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CompletionSyncV1Response]:
        """
        Runs a sync prompt completion on an LLM.

        Parameters
        ----------
        model_endpoint_name : str

        prompt : str

        max_new_tokens : int

        temperature : float

        stop_sequences : typing.Optional[typing.Sequence[str]]

        return_token_log_probs : typing.Optional[bool]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        top_k : typing.Optional[int]

        top_p : typing.Optional[float]

        include_stop_str_in_output : typing.Optional[bool]

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]

        guided_regex : typing.Optional[str]

        guided_choice : typing.Optional[typing.Sequence[str]]

        guided_grammar : typing.Optional[str]

        skip_special_tokens : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CompletionSyncV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/completions-sync",
            method="POST",
            params={
                "model_endpoint_name": model_endpoint_name,
            },
            json={
                "prompt": prompt,
                "max_new_tokens": max_new_tokens,
                "temperature": temperature,
                "stop_sequences": stop_sequences,
                "return_token_log_probs": return_token_log_probs,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "top_k": top_k,
                "top_p": top_p,
                "include_stop_str_in_output": include_stop_str_in_output,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "skip_special_tokens": skip_special_tokens,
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
                    CompletionSyncV1Response,
                    parse_obj_as(
                        type_=CompletionSyncV1Response,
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

    def create_completion_stream_task_v1llm_completions_stream_post(
        self,
        *,
        model_endpoint_name: str,
        prompt: str,
        max_new_tokens: int,
        temperature: float,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        return_token_log_probs: typing.Optional[bool] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CompletionStreamV1Response]:
        """
        Runs a stream prompt completion on an LLM.

        Parameters
        ----------
        model_endpoint_name : str

        prompt : str

        max_new_tokens : int

        temperature : float

        stop_sequences : typing.Optional[typing.Sequence[str]]

        return_token_log_probs : typing.Optional[bool]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        top_k : typing.Optional[int]

        top_p : typing.Optional[float]

        include_stop_str_in_output : typing.Optional[bool]

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]

        guided_regex : typing.Optional[str]

        guided_choice : typing.Optional[typing.Sequence[str]]

        guided_grammar : typing.Optional[str]

        skip_special_tokens : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CompletionStreamV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/completions-stream",
            method="POST",
            params={
                "model_endpoint_name": model_endpoint_name,
            },
            json={
                "prompt": prompt,
                "max_new_tokens": max_new_tokens,
                "temperature": temperature,
                "stop_sequences": stop_sequences,
                "return_token_log_probs": return_token_log_probs,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "top_k": top_k,
                "top_p": top_p,
                "include_stop_str_in_output": include_stop_str_in_output,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "skip_special_tokens": skip_special_tokens,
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
                    CompletionStreamV1Response,
                    parse_obj_as(
                        type_=CompletionStreamV1Response,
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

    def list_fine_tunes_v1llm_fine_tunes_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListFineTunesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListFineTunesResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/fine-tunes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFineTunesResponse,
                    parse_obj_as(
                        type_=ListFineTunesResponse,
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

    def create_fine_tune_v1llm_fine_tunes_post(
        self,
        *,
        model: str,
        training_file: str,
        hyperparameters: typing.Dict[str, CreateFineTuneRequestHyperparametersValue],
        validation_file: typing.Optional[str] = OMIT,
        suffix: typing.Optional[str] = OMIT,
        wandb_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateFineTuneResponse]:
        """
        Parameters
        ----------
        model : str

        training_file : str

        hyperparameters : typing.Dict[str, CreateFineTuneRequestHyperparametersValue]

        validation_file : typing.Optional[str]

        suffix : typing.Optional[str]

        wandb_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateFineTuneResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/fine-tunes",
            method="POST",
            json={
                "model": model,
                "training_file": training_file,
                "validation_file": validation_file,
                "hyperparameters": convert_and_respect_annotation_metadata(
                    object_=hyperparameters,
                    annotation=typing.Dict[str, CreateFineTuneRequestHyperparametersValue],
                    direction="write",
                ),
                "suffix": suffix,
                "wandb_config": wandb_config,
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
                    CreateFineTuneResponse,
                    parse_obj_as(
                        type_=CreateFineTuneResponse,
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

    def get_fine_tune_v1llm_fine_tunes_fine_tune_id_get(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFineTuneResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFineTuneResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFineTuneResponse,
                    parse_obj_as(
                        type_=GetFineTuneResponse,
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

    def cancel_fine_tune_v1llm_fine_tunes_fine_tune_id_cancel_put(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelFineTuneResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelFineTuneResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}/cancel",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelFineTuneResponse,
                    parse_obj_as(
                        type_=CancelFineTuneResponse,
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

    def get_fine_tune_events_v1llm_fine_tunes_fine_tune_id_events_get(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFineTuneEventsResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFineTuneEventsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFineTuneEventsResponse,
                    parse_obj_as(
                        type_=GetFineTuneEventsResponse,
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

    def download_model_endpoint_v1llm_model_endpoints_download_post(
        self,
        *,
        model_name: str,
        download_format: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ModelDownloadResponse]:
        """
        Parameters
        ----------
        model_name : str
            Name of the fine tuned model

        download_format : typing.Optional[str]
            Format that you want the downloaded urls to be compatible with. Currently only supports hugging_face

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelDownloadResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints/download",
            method="POST",
            json={
                "model_name": model_name,
                "download_format": download_format,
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
                    ModelDownloadResponse,
                    parse_obj_as(
                        type_=ModelDownloadResponse,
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

    def create_batch_completions_v1llm_batch_completions_post(
        self,
        *,
        output_data_path: str,
        model_config: CreateBatchCompletionsV1ModelConfig,
        input_data_path: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        data_parallelism: typing.Optional[int] = OMIT,
        max_runtime_sec: typing.Optional[int] = OMIT,
        priority: typing.Optional[str] = OMIT,
        tool_config: typing.Optional[ToolConfig] = OMIT,
        cpus: typing.Optional[CreateBatchCompletionsV1RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[CreateBatchCompletionsV1RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[CreateBatchCompletionsV1RequestStorage] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        content: typing.Optional[CreateBatchCompletionsV1RequestContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateBatchCompletionsV1Response]:
        """
        Parameters
        ----------
        output_data_path : str
            Path to the output file. The output file will be a JSON file of type List[CompletionOutput].

        model_config : CreateBatchCompletionsV1ModelConfig

        input_data_path : typing.Optional[str]
            Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        labels : typing.Optional[typing.Dict[str, str]]
            Labels to attach to the batch inference job.

        data_parallelism : typing.Optional[int]
            Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.

        max_runtime_sec : typing.Optional[int]
            Maximum runtime of the batch inference in seconds. Default to one day.

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        tool_config : typing.Optional[ToolConfig]

            Configuration for tool use.
            NOTE: this config is highly experimental and signature will change significantly in future iterations.

        cpus : typing.Optional[CreateBatchCompletionsV1RequestCpus]
            CPUs to use for the batch inference.

        gpus : typing.Optional[int]
            Number of GPUs to use for the batch inference.

        memory : typing.Optional[CreateBatchCompletionsV1RequestMemory]
            Amount of memory to use for the batch inference.

        gpu_type : typing.Optional[GpuType]
            GPU type to use for the batch inference.

        storage : typing.Optional[CreateBatchCompletionsV1RequestStorage]
            Storage to use for the batch inference.

        nodes_per_worker : typing.Optional[int]
            Number of nodes per worker for the batch inference.

        content : typing.Optional[CreateBatchCompletionsV1RequestContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateBatchCompletionsV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/llm/batch-completions",
            method="POST",
            json={
                "input_data_path": input_data_path,
                "output_data_path": output_data_path,
                "labels": labels,
                "data_parallelism": data_parallelism,
                "max_runtime_sec": max_runtime_sec,
                "priority": priority,
                "tool_config": convert_and_respect_annotation_metadata(
                    object_=tool_config, annotation=ToolConfig, direction="write"
                ),
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[CreateBatchCompletionsV1RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[CreateBatchCompletionsV1RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage,
                    annotation=typing.Optional[CreateBatchCompletionsV1RequestStorage],
                    direction="write",
                ),
                "nodes_per_worker": nodes_per_worker,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=CreateBatchCompletionsV1RequestContent, direction="write"
                ),
                "model_config": convert_and_respect_annotation_metadata(
                    object_=model_config, annotation=CreateBatchCompletionsV1ModelConfig, direction="write"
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
                    CreateBatchCompletionsV1Response,
                    parse_obj_as(
                        type_=CreateBatchCompletionsV1Response,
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

    def list_files_v1files_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListFilesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListFilesResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/files",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFilesResponse,
                    parse_obj_as(
                        type_=ListFilesResponse,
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

    def upload_file_v1files_post(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UploadFileResponse]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/files",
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
                    UploadFileResponse,
                    parse_obj_as(
                        type_=UploadFileResponse,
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

    def get_file_v1files_file_id_get(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFileResponse]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileResponse,
                    parse_obj_as(
                        type_=GetFileResponse,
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

    def delete_file_v1files_file_id_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteFileResponse]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteFileResponse,
                    parse_obj_as(
                        type_=DeleteFileResponse,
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

    def get_file_content_v1files_file_id_content_get(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFileContentResponse]:
        """
        Describe the LLM Model endpoint with given name.

        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFileContentResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}/content",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileContentResponse,
                    parse_obj_as(
                        type_=GetFileContentResponse,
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

    def list_triggers_v1triggers_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListTriggersV1Response]:
        """
        Lists descriptions of all triggers

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListTriggersV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/triggers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTriggersV1Response,
                    parse_obj_as(
                        type_=ListTriggersV1Response,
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

    def create_trigger_v1triggers_post(
        self,
        *,
        name: str,
        cron_schedule: str,
        bundle_id: str,
        default_job_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_job_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateTriggerV1Response]:
        """
        Creates and runs a trigger

        Parameters
        ----------
        name : str

        cron_schedule : str

        bundle_id : str

        default_job_config : typing.Optional[typing.Dict[str, typing.Any]]

        default_job_metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateTriggerV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/triggers",
            method="POST",
            json={
                "name": name,
                "cron_schedule": cron_schedule,
                "bundle_id": bundle_id,
                "default_job_config": default_job_config,
                "default_job_metadata": default_job_metadata,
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
                    CreateTriggerV1Response,
                    parse_obj_as(
                        type_=CreateTriggerV1Response,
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

    def get_trigger_v1triggers_trigger_id_get(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetTriggerV1Response]:
        """
        Describes the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetTriggerV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTriggerV1Response,
                    parse_obj_as(
                        type_=GetTriggerV1Response,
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

    def update_trigger_v1triggers_trigger_id_put(
        self,
        trigger_id: str,
        *,
        cron_schedule: typing.Optional[str] = OMIT,
        suspend: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateTriggerV1Response]:
        """
        Updates the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        cron_schedule : typing.Optional[str]

        suspend : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateTriggerV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="PUT",
            json={
                "cron_schedule": cron_schedule,
                "suspend": suspend,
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
                    UpdateTriggerV1Response,
                    parse_obj_as(
                        type_=UpdateTriggerV1Response,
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

    def delete_trigger_v1triggers_trigger_id_delete(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteTriggerV1Response]:
        """
        Deletes the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteTriggerV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteTriggerV1Response,
                    parse_obj_as(
                        type_=DeleteTriggerV1Response,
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

    def batch_completions_v2batch_completions_post(
        self,
        *,
        output_data_path: str,
        model_config: BatchCompletionsModelConfig,
        input_data_path: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        data_parallelism: typing.Optional[int] = OMIT,
        max_runtime_sec: typing.Optional[int] = OMIT,
        priority: typing.Optional[str] = OMIT,
        tool_config: typing.Optional[ToolConfig] = OMIT,
        cpus: typing.Optional[CreateBatchCompletionsV2RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[CreateBatchCompletionsV2RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[CreateBatchCompletionsV2RequestStorage] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        content: typing.Optional[CreateBatchCompletionsV2RequestContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchCompletionsJob]:
        """
        Parameters
        ----------
        output_data_path : str
            Path to the output file. The output file will be a JSON file of type List[CompletionOutput].

        model_config : BatchCompletionsModelConfig
            Model configuration for the batch inference. Hardware configurations are inferred.

        input_data_path : typing.Optional[str]
            Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        labels : typing.Optional[typing.Dict[str, str]]
            Labels to attach to the batch inference job.

        data_parallelism : typing.Optional[int]
            Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.

        max_runtime_sec : typing.Optional[int]
            Maximum runtime of the batch inference in seconds. Default to one day.

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        tool_config : typing.Optional[ToolConfig]

            Configuration for tool use.
            NOTE: this config is highly experimental and signature will change significantly in future iterations.

        cpus : typing.Optional[CreateBatchCompletionsV2RequestCpus]
            CPUs to use for the batch inference.

        gpus : typing.Optional[int]
            Number of GPUs to use for the batch inference.

        memory : typing.Optional[CreateBatchCompletionsV2RequestMemory]
            Amount of memory to use for the batch inference.

        gpu_type : typing.Optional[GpuType]
            GPU type to use for the batch inference.

        storage : typing.Optional[CreateBatchCompletionsV2RequestStorage]
            Storage to use for the batch inference.

        nodes_per_worker : typing.Optional[int]
            Number of nodes per worker for the batch inference.

        content : typing.Optional[CreateBatchCompletionsV2RequestContent]

            Either `input_data_path` or `content` needs to be provided.
            When input_data_path is provided, the input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchCompletionsJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/batch-completions",
            method="POST",
            json={
                "input_data_path": input_data_path,
                "output_data_path": output_data_path,
                "labels": labels,
                "data_parallelism": data_parallelism,
                "max_runtime_sec": max_runtime_sec,
                "priority": priority,
                "tool_config": convert_and_respect_annotation_metadata(
                    object_=tool_config, annotation=ToolConfig, direction="write"
                ),
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[CreateBatchCompletionsV2RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[CreateBatchCompletionsV2RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage,
                    annotation=typing.Optional[CreateBatchCompletionsV2RequestStorage],
                    direction="write",
                ),
                "nodes_per_worker": nodes_per_worker,
                "content": convert_and_respect_annotation_metadata(
                    object_=content,
                    annotation=typing.Optional[CreateBatchCompletionsV2RequestContent],
                    direction="write",
                ),
                "model_config": convert_and_respect_annotation_metadata(
                    object_=model_config, annotation=BatchCompletionsModelConfig, direction="write"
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
                    BatchCompletionsJob,
                    parse_obj_as(
                        type_=BatchCompletionsJob,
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

    def get_batch_completion_v2batch_completions_batch_completion_id_get(
        self, batch_completion_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetBatchCompletionV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetBatchCompletionV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBatchCompletionV2Response,
                    parse_obj_as(
                        type_=GetBatchCompletionV2Response,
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

    def update_batch_completion_v2batch_completions_batch_completion_id_post(
        self,
        batch_completion_id: str,
        *,
        job_id: str,
        priority: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateBatchCompletionsV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        job_id : str
            ID of the batch completions job

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateBatchCompletionsV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}",
            method="POST",
            json={
                "job_id": job_id,
                "priority": priority,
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
                    UpdateBatchCompletionsV2Response,
                    parse_obj_as(
                        type_=UpdateBatchCompletionsV2Response,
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

    def cancel_batch_completion_v2batch_completions_batch_completion_id_actions_cancel_post(
        self, batch_completion_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelBatchCompletionsV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelBatchCompletionsV2Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}/actions/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelBatchCompletionsV2Response,
                    parse_obj_as(
                        type_=CancelBatchCompletionsV2Response,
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

    def chat_completion_v2chat_completions_post(
        self,
        *,
        messages: typing.Sequence[ChatCompletionRequestMessage],
        model: str,
        best_of: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        use_beam_search: typing.Optional[bool] = OMIT,
        length_penalty: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        early_stopping: typing.Optional[bool] = OMIT,
        stop_token_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        ignore_eos: typing.Optional[bool] = OMIT,
        min_tokens: typing.Optional[int] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        spaces_between_special_tokens: typing.Optional[bool] = OMIT,
        echo: typing.Optional[bool] = OMIT,
        add_generation_prompt: typing.Optional[bool] = OMIT,
        continue_final_message: typing.Optional[bool] = OMIT,
        add_special_tokens: typing.Optional[bool] = OMIT,
        documents: typing.Optional[typing.Sequence[typing.Dict[str, str]]] = OMIT,
        chat_template: typing.Optional[str] = OMIT,
        chat_template_kwargs: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        guided_decoding_backend: typing.Optional[str] = OMIT,
        guided_whitespace_pattern: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        user: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[ServiceTier] = OMIT,
        modalities: typing.Optional[ResponseModalities] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        web_search_options: typing.Optional[WebSearchOptions] = OMIT,
        top_logprobs: typing.Optional[int] = OMIT,
        response_format: typing.Optional[ChatCompletionV2RequestResponseFormat] = OMIT,
        audio: typing.Optional[Audio2] = OMIT,
        store: typing.Optional[bool] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stop: typing.Optional[StopConfiguration] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[bool] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        prediction: typing.Optional[PredictionContent] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        tools: typing.Optional[typing.Sequence[ChatCompletionTool]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionToolChoiceOption] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        function_call: typing.Optional[ChatCompletionV2RequestFunctionCall] = OMIT,
        functions: typing.Optional[typing.Sequence[ChatCompletionFunctions]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChatCompletionV2ChatCompletionsPostResponse]:
        """
        Parameters
        ----------
        messages : typing.Sequence[ChatCompletionRequestMessage]
            A list of messages comprising the conversation so far. Depending on the
            [model](/docs/models) you use, different message types (modalities) are
            supported, like [text](/docs/guides/text-generation),
            [images](/docs/guides/vision), and [audio](/docs/guides/audio).

        model : str
            ID of the model to use.

        best_of : typing.Optional[int]
            Number of output sequences that are generated from the prompt.
                        From these `best_of` sequences, the top `n` sequences are returned.
                        `best_of` must be greater than or equal to `n`. This is treated as
                        the beam width when `use_beam_search` is True. By default, `best_of`
                        is set to `n`.

        top_k : typing.Optional[int]
            Controls the number of top tokens to consider. -1 means consider all tokens.

        min_p : typing.Optional[float]
            Float that represents the minimum probability for a token to be
                        considered, relative to the probability of the most likely token.
                        Must be in [0, 1]. Set to 0 to disable this.

        use_beam_search : typing.Optional[bool]
            Whether to use beam search for sampling.

        length_penalty : typing.Optional[float]
            Float that penalizes sequences based on their length.
                        Used in beam search.

        repetition_penalty : typing.Optional[float]
            Float that penalizes new tokens based on whether
                        they appear in the prompt and the generated text so far. Values > 1
                        encourage the model to use new tokens, while values < 1 encourage
                        the model to repeat tokens.

        early_stopping : typing.Optional[bool]
            Controls the stopping condition for beam search. It
                        accepts the following values: `True`, where the generation stops as
                        soon as there are `best_of` complete candidates; `False`, where an
                        heuristic is applied and the generation stops when is it very
                        unlikely to find better candidates; `"never"`, where the beam search
                        procedure only stops when there cannot be better candidates
                        (canonical beam search algorithm).

        stop_token_ids : typing.Optional[typing.Sequence[int]]
            List of tokens that stop the generation when they are
                        generated. The returned output will contain the stop tokens unless
                        the stop tokens are special tokens.

        include_stop_str_in_output : typing.Optional[bool]
            Whether to include the stop strings in
                        output text. Defaults to False.

        ignore_eos : typing.Optional[bool]
            Whether to ignore the EOS token and continue generating
                        tokens after the EOS token is generated.

        min_tokens : typing.Optional[int]
            Minimum number of tokens to generate per output sequence
                        before EOS or stop_token_ids can be generated

        skip_special_tokens : typing.Optional[bool]
            Whether to skip special tokens in the output. Only supported in vllm.

        spaces_between_special_tokens : typing.Optional[bool]
            Whether to add spaces between special tokens in the output. Only supported in vllm.

        echo : typing.Optional[bool]
            If true, the new message will be prepended with the last message if they belong to the same role.

        add_generation_prompt : typing.Optional[bool]
            If true, the generation prompt will be added to the chat template. This is a parameter used by chat template in tokenizer config of the model.

        continue_final_message : typing.Optional[bool]
            If this is set, the chat will be formatted so that the final message in the chat is open-ended, without any EOS tokens. The model will continue this message rather than starting a new one. This allows you to "prefill" part of the model's response for it. Cannot be used at the same time as `add_generation_prompt`.

        add_special_tokens : typing.Optional[bool]
            If true, special tokens (e.g. BOS) will be added to the prompt on top of what is added by the chat template. For most models, the chat template takes care of adding the special tokens so this should be set to false (as is the default).

        documents : typing.Optional[typing.Sequence[typing.Dict[str, str]]]
            A list of dicts representing documents that will be accessible to the model if it is performing RAG (retrieval-augmented generation). If the template does not support RAG, this argument will have no effect. We recommend that each document should be a dict containing "title" and "text" keys.

        chat_template : typing.Optional[str]
            A Jinja template to use for this conversion. As of transformers v4.44, default chat template is no longer allowed, so you must provide a chat template if the model's tokenizer does not define one and no override template is given

        chat_template_kwargs : typing.Optional[typing.Dict[str, typing.Any]]
            Additional kwargs to pass to the template renderer. Will be accessible by the chat template.

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]
            JSON schema for guided decoding. Only supported in vllm.

        guided_regex : typing.Optional[str]
            Regex for guided decoding. Only supported in vllm.

        guided_choice : typing.Optional[typing.Sequence[str]]
            Choices for guided decoding. Only supported in vllm.

        guided_grammar : typing.Optional[str]
            Context-free grammar for guided decoding. Only supported in vllm.

        guided_decoding_backend : typing.Optional[str]
            If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'

        guided_whitespace_pattern : typing.Optional[str]
            If specified, will override the default whitespace pattern for guided json decoding.

        priority : typing.Optional[int]
            The priority of the request (lower means earlier handling; default: 0). Any priority other than 0 will raise an error if the served model does not use priority scheduling.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling,
            where the model considers the results of the tokens with top_p probability
            mass. So 0.1 means only the tokens comprising the top 10% probability mass
            are considered.

            We generally recommend altering this or `temperature` but not both.

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        service_tier : typing.Optional[ServiceTier]

        modalities : typing.Optional[ResponseModalities]

        reasoning_effort : typing.Optional[ReasoningEffort]

        max_completion_tokens : typing.Optional[int]
            An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            their existing frequency in the text so far, decreasing the model's
            likelihood to repeat the same line verbatim.

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            whether they appear in the text so far, increasing the model's likelihood
            to talk about new topics.

        web_search_options : typing.Optional[WebSearchOptions]
            This tool searches the web for relevant results to use in a response.
            Learn more about the [web search tool](/docs/guides/tools-web-search?api-mode=chat).

        top_logprobs : typing.Optional[int]
            An integer between 0 and 20 specifying the number of most likely tokens to
            return at each token position, each with an associated log probability.
            `logprobs` must be set to `true` if this parameter is used.

        response_format : typing.Optional[ChatCompletionV2RequestResponseFormat]
            An object specifying the format that the model must output.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
            Structured Outputs which ensures the model will match your supplied JSON
            schema. Learn more in the [Structured Outputs
            guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables the older JSON mode, which
            ensures the message the model generates is valid JSON. Using `json_schema`
            is preferred for models that support it.

        audio : typing.Optional[Audio2]
            Parameters for audio output. Required when audio output is requested with
            `modalities: ["audio"]`. [Learn more](/docs/guides/audio).

        store : typing.Optional[bool]
            Whether or not to store the output of this chat completion request for
            use in our [model distillation](/docs/guides/distillation) or
            [evals](/docs/guides/evals) products.

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stop : typing.Optional[StopConfiguration]

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the
            tokenizer) to an associated bias value from -100 to 100. Mathematically,
            the bias is added to the logits generated by the model prior to sampling.
            The exact effect will vary per model, but values between -1 and 1 should
            decrease or increase likelihood of selection; values like -100 or 100
            should result in a ban or exclusive selection of the relevant token.

        logprobs : typing.Optional[bool]
            Whether to return log probabilities of the output tokens or not. If true,
            returns the log probabilities of each output token returned in the
            `content` of `message`.

        max_tokens : typing.Optional[int]
            The maximum number of [tokens](/tokenizer) that can be generated in the
            chat completion. This value can be used to control
            [costs](https://openai.com/api/pricing/) for text generated via API.

            This value is now deprecated in favor of `max_completion_tokens`, and is
            not compatible with [o-series models](/docs/guides/reasoning).

        n : typing.Optional[int]
            How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.

        prediction : typing.Optional[PredictionContent]
            Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
            which can greatly improve response times when large parts of the model
            response are known ahead of time. This is most common when you are
            regenerating a file with only minor changes to most of the content.

        seed : typing.Optional[int]
            This feature is in Beta.
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        tools : typing.Optional[typing.Sequence[ChatCompletionTool]]
            A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

        tool_choice : typing.Optional[ChatCompletionToolChoiceOption]

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        function_call : typing.Optional[ChatCompletionV2RequestFunctionCall]
            Deprecated in favor of `tool_choice`.

            Controls which (if any) function is called by the model.

            `none` means the model will not call a function and instead generates a
            message.

            `auto` means the model can pick between generating a message or calling a
            function.

            Specifying a particular function via `{"name": "my_function"}` forces the
            model to call that function.

            `none` is the default when no functions are present. `auto` is the default
            if functions are present.

        functions : typing.Optional[typing.Sequence[ChatCompletionFunctions]]
            Deprecated in favor of `tools`.

            A list of functions the model may generate JSON inputs for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChatCompletionV2ChatCompletionsPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/chat/completions",
            method="POST",
            json={
                "best_of": best_of,
                "top_k": top_k,
                "min_p": min_p,
                "use_beam_search": use_beam_search,
                "length_penalty": length_penalty,
                "repetition_penalty": repetition_penalty,
                "early_stopping": early_stopping,
                "stop_token_ids": stop_token_ids,
                "include_stop_str_in_output": include_stop_str_in_output,
                "ignore_eos": ignore_eos,
                "min_tokens": min_tokens,
                "skip_special_tokens": skip_special_tokens,
                "spaces_between_special_tokens": spaces_between_special_tokens,
                "echo": echo,
                "add_generation_prompt": add_generation_prompt,
                "continue_final_message": continue_final_message,
                "add_special_tokens": add_special_tokens,
                "documents": documents,
                "chat_template": chat_template,
                "chat_template_kwargs": chat_template_kwargs,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "guided_decoding_backend": guided_decoding_backend,
                "guided_whitespace_pattern": guided_whitespace_pattern,
                "priority": priority,
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "user": user,
                "service_tier": service_tier,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatCompletionRequestMessage], direction="write"
                ),
                "model": model,
                "modalities": modalities,
                "reasoning_effort": reasoning_effort,
                "max_completion_tokens": max_completion_tokens,
                "frequency_penalty": frequency_penalty,
                "presence_penalty": presence_penalty,
                "web_search_options": convert_and_respect_annotation_metadata(
                    object_=web_search_options, annotation=WebSearchOptions, direction="write"
                ),
                "top_logprobs": top_logprobs,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[ChatCompletionV2RequestResponseFormat],
                    direction="write",
                ),
                "audio": convert_and_respect_annotation_metadata(object_=audio, annotation=Audio2, direction="write"),
                "store": store,
                "stream": stream,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[StopConfiguration], direction="write"
                ),
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "max_tokens": max_tokens,
                "n": n,
                "prediction": convert_and_respect_annotation_metadata(
                    object_=prediction, annotation=PredictionContent, direction="write"
                ),
                "seed": seed,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=ChatCompletionStreamOptions, direction="write"
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Optional[typing.Sequence[ChatCompletionTool]], direction="write"
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=ChatCompletionToolChoiceOption, direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "function_call": convert_and_respect_annotation_metadata(
                    object_=function_call,
                    annotation=typing.Optional[ChatCompletionV2RequestFunctionCall],
                    direction="write",
                ),
                "functions": convert_and_respect_annotation_metadata(
                    object_=functions,
                    annotation=typing.Optional[typing.Sequence[ChatCompletionFunctions]],
                    direction="write",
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
                    ChatCompletionV2ChatCompletionsPostResponse,
                    parse_obj_as(
                        type_=ChatCompletionV2ChatCompletionsPostResponse,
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

    def completion_v2completions_post(
        self,
        *,
        model: str,
        best_of: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        use_beam_search: typing.Optional[bool] = OMIT,
        length_penalty: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        early_stopping: typing.Optional[bool] = OMIT,
        stop_token_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        ignore_eos: typing.Optional[bool] = OMIT,
        min_tokens: typing.Optional[int] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        spaces_between_special_tokens: typing.Optional[bool] = OMIT,
        add_special_tokens: typing.Optional[bool] = OMIT,
        response_format: typing.Optional[CompletionV2RequestResponseFormat] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        guided_decoding_backend: typing.Optional[str] = OMIT,
        guided_whitespace_pattern: typing.Optional[str] = OMIT,
        prompt: typing.Optional[CompletionV2RequestPrompt] = OMIT,
        echo: typing.Optional[bool] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[int] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stop: typing.Optional[StopConfiguration] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        suffix: typing.Optional[str] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CompletionV2CompletionsPostResponse]:
        """
        Parameters
        ----------
        model : str
            ID of the model to use.

        best_of : typing.Optional[int]
            Generates `best_of` completions server-side and returns the "best" (the one with the highest log probability per token). Results cannot be streamed.

            When used with `n`, `best_of` controls the number of candidate completions and `n` specifies how many to return – `best_of` must be greater than `n`.

            **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.

        top_k : typing.Optional[int]
            Controls the number of top tokens to consider. -1 means consider all tokens.

        min_p : typing.Optional[float]
            Float that represents the minimum probability for a token to be
                        considered, relative to the probability of the most likely token.
                        Must be in [0, 1]. Set to 0 to disable this.

        use_beam_search : typing.Optional[bool]
            Whether to use beam search for sampling.

        length_penalty : typing.Optional[float]
            Float that penalizes sequences based on their length.
                        Used in beam search.

        repetition_penalty : typing.Optional[float]
            Float that penalizes new tokens based on whether
                        they appear in the prompt and the generated text so far. Values > 1
                        encourage the model to use new tokens, while values < 1 encourage
                        the model to repeat tokens.

        early_stopping : typing.Optional[bool]
            Controls the stopping condition for beam search. It
                        accepts the following values: `True`, where the generation stops as
                        soon as there are `best_of` complete candidates; `False`, where an
                        heuristic is applied and the generation stops when is it very
                        unlikely to find better candidates; `"never"`, where the beam search
                        procedure only stops when there cannot be better candidates
                        (canonical beam search algorithm).

        stop_token_ids : typing.Optional[typing.Sequence[int]]
            List of tokens that stop the generation when they are
                        generated. The returned output will contain the stop tokens unless
                        the stop tokens are special tokens.

        include_stop_str_in_output : typing.Optional[bool]
            Whether to include the stop strings in output text.

        ignore_eos : typing.Optional[bool]
            Whether to ignore the EOS token and continue generating
                        tokens after the EOS token is generated.

        min_tokens : typing.Optional[int]
            Minimum number of tokens to generate per output sequence
                        before EOS or stop_token_ids can be generated

        skip_special_tokens : typing.Optional[bool]
            Whether to skip special tokens in the output. Only supported in vllm.

        spaces_between_special_tokens : typing.Optional[bool]
            Whether to add spaces between special tokens in the output. Only supported in vllm.

        add_special_tokens : typing.Optional[bool]
            If true (the default), special tokens (e.g. BOS) will be added to the prompt.

        response_format : typing.Optional[CompletionV2RequestResponseFormat]
            Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]
            JSON schema for guided decoding. Only supported in vllm.

        guided_regex : typing.Optional[str]
            Regex for guided decoding. Only supported in vllm.

        guided_choice : typing.Optional[typing.Sequence[str]]
            Choices for guided decoding. Only supported in vllm.

        guided_grammar : typing.Optional[str]
            Context-free grammar for guided decoding. Only supported in vllm.

        guided_decoding_backend : typing.Optional[str]
            If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'

        guided_whitespace_pattern : typing.Optional[str]
            If specified, will override the default whitespace pattern for guided json decoding.

        prompt : typing.Optional[CompletionV2RequestPrompt]
            The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.

            Note that <|endoftext|> is the document separator that the model sees during training, so if a prompt is not specified the model will generate as if from the beginning of a new document.

        echo : typing.Optional[bool]
            Echo back the prompt in addition to the completion

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim.

            [See more information about frequency and presence penalties.](/docs/guides/text-generation)

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this [tokenizer tool](/tokenizer?view=bpe) to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token.

            As an example, you can pass `{"50256": -100}` to prevent the <|endoftext|> token from being generated.

        logprobs : typing.Optional[int]
            Include the log probabilities on the `logprobs` most likely output tokens, as well the chosen tokens. For example, if `logprobs` is 5, the API will return a list of the 5 most likely tokens. The API will always return the `logprob` of the sampled token, so there may be up to `logprobs+1` elements in the response.

            The maximum value for `logprobs` is 5.

        max_tokens : typing.Optional[int]
            The maximum number of [tokens](/tokenizer) that can be generated in the completion.

            The token count of your prompt plus `max_tokens` cannot exceed the model's context length. [Example Python code](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken) for counting tokens.

        n : typing.Optional[int]
            How many completions to generate for each prompt.

            **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics.

            [See more information about frequency and presence penalties.](/docs/guides/text-generation)

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.

            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        stop : typing.Optional[StopConfiguration]

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        suffix : typing.Optional[str]
            The suffix that comes after a completion of inserted text.

            This parameter is only supported for `gpt-3.5-turbo-instruct`.

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or `temperature` but not both.

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CompletionV2CompletionsPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/completions",
            method="POST",
            json={
                "best_of": best_of,
                "top_k": top_k,
                "min_p": min_p,
                "use_beam_search": use_beam_search,
                "length_penalty": length_penalty,
                "repetition_penalty": repetition_penalty,
                "early_stopping": early_stopping,
                "stop_token_ids": stop_token_ids,
                "include_stop_str_in_output": include_stop_str_in_output,
                "ignore_eos": ignore_eos,
                "min_tokens": min_tokens,
                "skip_special_tokens": skip_special_tokens,
                "spaces_between_special_tokens": spaces_between_special_tokens,
                "add_special_tokens": add_special_tokens,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CompletionV2RequestResponseFormat],
                    direction="write",
                ),
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "guided_decoding_backend": guided_decoding_backend,
                "guided_whitespace_pattern": guided_whitespace_pattern,
                "model": model,
                "prompt": convert_and_respect_annotation_metadata(
                    object_=prompt, annotation=typing.Optional[CompletionV2RequestPrompt], direction="write"
                ),
                "echo": echo,
                "frequency_penalty": frequency_penalty,
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "max_tokens": max_tokens,
                "n": n,
                "presence_penalty": presence_penalty,
                "seed": seed,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[StopConfiguration], direction="write"
                ),
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=ChatCompletionStreamOptions, direction="write"
                ),
                "suffix": suffix,
                "temperature": temperature,
                "top_p": top_p,
                "user": user,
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
                    CompletionV2CompletionsPostResponse,
                    parse_obj_as(
                        type_=CompletionV2CompletionsPostResponse,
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

    def healthcheck_healthcheck_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "healthcheck",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def healthcheck_healthz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "healthz",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def healthcheck_readyz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "readyz",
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

    async def create_batch_job_v1batch_jobs_post(
        self,
        *,
        model_bundle_id: str,
        input_path: str,
        serialization_format: BatchJobSerializationFormat,
        labels: typing.Dict[str, str],
        resource_requests: CreateBatchJobResourceRequests,
        timeout_seconds: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateBatchJobV1Response]:
        """
        Runs a batch job.

        Parameters
        ----------
        model_bundle_id : str

        input_path : str

        serialization_format : BatchJobSerializationFormat

        labels : typing.Dict[str, str]

        resource_requests : CreateBatchJobResourceRequests

        timeout_seconds : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/batch-jobs",
            method="POST",
            json={
                "model_bundle_id": model_bundle_id,
                "input_path": input_path,
                "serialization_format": serialization_format,
                "labels": labels,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateBatchJobResourceRequests, direction="write"
                ),
                "timeout_seconds": timeout_seconds,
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
                    CreateBatchJobV1Response,
                    parse_obj_as(
                        type_=CreateBatchJobV1Response,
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

    async def get_batch_job_v1batch_jobs_batch_job_id_get(
        self, batch_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetBatchJobV1Response]:
        """
        Gets a batch job.

        Parameters
        ----------
        batch_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batch-jobs/{encode_path_param(batch_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBatchJobV1Response,
                    parse_obj_as(
                        type_=GetBatchJobV1Response,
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

    async def update_batch_job_v1batch_jobs_batch_job_id_put(
        self, batch_job_id: str, *, cancel: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UpdateBatchJobV1Response]:
        """
        Updates a batch job.

        Parameters
        ----------
        batch_job_id : str

        cancel : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batch-jobs/{encode_path_param(batch_job_id)}",
            method="PUT",
            json={
                "cancel": cancel,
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
                    UpdateBatchJobV1Response,
                    parse_obj_as(
                        type_=UpdateBatchJobV1Response,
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

    async def list_docker_image_batch_jobs_v1docker_image_batch_jobs_get(
        self, *, trigger_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListDockerImageBatchJobsV1Response]:
        """
        Lists docker image batch jobs spawned by trigger with given ID

        Parameters
        ----------
        trigger_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListDockerImageBatchJobsV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-jobs",
            method="GET",
            params={
                "trigger_id": trigger_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDockerImageBatchJobsV1Response,
                    parse_obj_as(
                        type_=ListDockerImageBatchJobsV1Response,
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

    async def create_docker_image_batch_job_v1docker_image_batch_jobs_post(
        self,
        *,
        labels: typing.Dict[str, str],
        docker_image_batch_job_bundle_name: typing.Optional[str] = OMIT,
        docker_image_batch_job_bundle_id: typing.Optional[str] = OMIT,
        job_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resource_requests: typing.Optional[CreateDockerImageBatchJobResourceRequests] = OMIT,
        override_job_max_runtime_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        labels : typing.Dict[str, str]

        docker_image_batch_job_bundle_name : typing.Optional[str]

        docker_image_batch_job_bundle_id : typing.Optional[str]

        job_config : typing.Optional[typing.Dict[str, typing.Any]]

        resource_requests : typing.Optional[CreateDockerImageBatchJobResourceRequests]

        override_job_max_runtime_s : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-jobs",
            method="POST",
            json={
                "docker_image_batch_job_bundle_name": docker_image_batch_job_bundle_name,
                "docker_image_batch_job_bundle_id": docker_image_batch_job_bundle_id,
                "job_config": job_config,
                "labels": labels,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateDockerImageBatchJobResourceRequests, direction="write"
                ),
                "override_job_max_runtime_s": override_job_max_runtime_s,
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
                    CreateDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=CreateDockerImageBatchJobV1Response,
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

    async def get_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_get(
        self, batch_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        batch_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-jobs/{encode_path_param(batch_job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=GetDockerImageBatchJobV1Response,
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

    async def update_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_put(
        self, batch_job_id: str, *, cancel: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UpdateDockerImageBatchJobV1Response]:
        """
        Parameters
        ----------
        batch_job_id : str

        cancel : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateDockerImageBatchJobV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-jobs/{encode_path_param(batch_job_id)}",
            method="PUT",
            json={
                "cancel": cancel,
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
                    UpdateDockerImageBatchJobV1Response,
                    parse_obj_as(
                        type_=UpdateDockerImageBatchJobV1Response,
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

    async def create_async_inference_task_v1async_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateAsyncTaskV1Response]:
        """
        Runs an async inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateAsyncTaskV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/async-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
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
                    CreateAsyncTaskV1Response,
                    parse_obj_as(
                        type_=CreateAsyncTaskV1Response,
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

    async def get_async_inference_task_v1async_tasks_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetAsyncTaskV1Response]:
        """
        Gets the status of an async inference task.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAsyncTaskV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/async-tasks/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAsyncTaskV1Response,
                    parse_obj_as(
                        type_=GetAsyncTaskV1Response,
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

    async def create_sync_inference_task_v1sync_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        timeout_seconds: typing.Optional[float] = OMIT,
        num_retries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SyncEndpointPredictV1Response]:
        """
        Runs a sync inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        timeout_seconds : typing.Optional[float]

        num_retries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SyncEndpointPredictV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/sync-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
                "timeout_seconds": timeout_seconds,
                "num_retries": num_retries,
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
                    SyncEndpointPredictV1Response,
                    parse_obj_as(
                        type_=SyncEndpointPredictV1Response,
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

    async def create_streaming_inference_task_v1streaming_tasks_post(
        self,
        *,
        model_endpoint_id: str,
        url: typing.Optional[str] = OMIT,
        args: typing.Optional[RequestSchema] = OMIT,
        cloudpickle: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        callback_auth: typing.Optional[CallbackAuth] = OMIT,
        return_pickled: typing.Optional[bool] = OMIT,
        destination_path: typing.Optional[str] = OMIT,
        timeout_seconds: typing.Optional[float] = OMIT,
        num_retries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Runs a streaming inference prediction.

        Parameters
        ----------
        model_endpoint_id : str

        url : typing.Optional[str]

        args : typing.Optional[RequestSchema]

        cloudpickle : typing.Optional[str]

        callback_url : typing.Optional[str]

        callback_auth : typing.Optional[CallbackAuth]

        return_pickled : typing.Optional[bool]

        destination_path : typing.Optional[str]

        timeout_seconds : typing.Optional[float]

        num_retries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/streaming-tasks",
            method="POST",
            params={
                "model_endpoint_id": model_endpoint_id,
            },
            json={
                "url": url,
                "args": args,
                "cloudpickle": cloudpickle,
                "callback_url": callback_url,
                "callback_auth": convert_and_respect_annotation_metadata(
                    object_=callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "return_pickled": return_pickled,
                "destination_path": destination_path,
                "timeout_seconds": timeout_seconds,
                "num_retries": num_retries,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def list_model_bundles_v1model_bundles_get(
        self,
        *,
        model_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListModelBundlesV1Response]:
        """
        Lists the ModelBundles owned by the current owner.

        Parameters
        ----------
        model_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListModelBundlesV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-bundles",
            method="GET",
            params={
                "model_name": model_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelBundlesV1Response,
                    parse_obj_as(
                        type_=ListModelBundlesV1Response,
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

    async def create_model_bundle_v1model_bundles_post(
        self,
        *,
        name: str,
        location: str,
        requirements: typing.Sequence[str],
        env_params: ModelBundleEnvironmentParams,
        packaging_type: ModelBundlePackagingType,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema_location: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateModelBundleV1Response]:
        """
        Creates a ModelBundle for the current user.

        Parameters
        ----------
        name : str

        location : str

        requirements : typing.Sequence[str]

        env_params : ModelBundleEnvironmentParams

        packaging_type : ModelBundlePackagingType

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        app_config : typing.Optional[typing.Dict[str, typing.Any]]

        schema_location : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateModelBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-bundles",
            method="POST",
            json={
                "name": name,
                "location": location,
                "requirements": requirements,
                "env_params": convert_and_respect_annotation_metadata(
                    object_=env_params, annotation=ModelBundleEnvironmentParams, direction="write"
                ),
                "packaging_type": packaging_type,
                "metadata": metadata,
                "app_config": app_config,
                "schema_location": schema_location,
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
                    CreateModelBundleV1Response,
                    parse_obj_as(
                        type_=CreateModelBundleV1Response,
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

    async def clone_model_bundle_with_changes_v1model_bundles_clone_with_changes_post(
        self,
        *,
        original_model_bundle_id: str,
        new_app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateModelBundleV1Response]:
        """
        Creates a ModelBundle by cloning an existing one and then applying changes on top.

        Parameters
        ----------
        original_model_bundle_id : str

        new_app_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateModelBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-bundles/clone-with-changes",
            method="POST",
            json={
                "original_model_bundle_id": original_model_bundle_id,
                "new_app_config": new_app_config,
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
                    CreateModelBundleV1Response,
                    parse_obj_as(
                        type_=CreateModelBundleV1Response,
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

    async def get_latest_model_bundle_v1model_bundles_latest_get(
        self, *, model_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelBundleV1Response]:
        """
        Gets the latest Model Bundle with the given name owned by the current owner.

        Parameters
        ----------
        model_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-bundles/latest",
            method="GET",
            params={
                "model_name": model_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV1Response,
                    parse_obj_as(
                        type_=ModelBundleV1Response,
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

    async def get_model_bundle_v1model_bundles_model_bundle_id_get(
        self, model_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelBundleV1Response]:
        """
        Gets the details for a given ModelBundle owned by the current owner.

        Parameters
        ----------
        model_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/model-bundles/{encode_path_param(model_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV1Response,
                    parse_obj_as(
                        type_=ModelBundleV1Response,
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

    async def list_model_bundles_v2model_bundles_get(
        self,
        *,
        model_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListModelBundlesV2Response]:
        """
        Lists the ModelBundles owned by the current owner.

        Parameters
        ----------
        model_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListModelBundlesV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/model-bundles",
            method="GET",
            params={
                "model_name": model_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelBundlesV2Response,
                    parse_obj_as(
                        type_=ListModelBundlesV2Response,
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

    async def create_model_bundle_v2model_bundles_post(
        self,
        *,
        name: str,
        schema_location: str,
        flavor: CreateModelBundleV2RequestFlavor,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateModelBundleV2Response]:
        """
        Creates a ModelBundle for the current user.

        Parameters
        ----------
        name : str

        schema_location : str

        flavor : CreateModelBundleV2RequestFlavor

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateModelBundleV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/model-bundles",
            method="POST",
            json={
                "name": name,
                "metadata": metadata,
                "schema_location": schema_location,
                "flavor": convert_and_respect_annotation_metadata(
                    object_=flavor, annotation=CreateModelBundleV2RequestFlavor, direction="write"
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
                    CreateModelBundleV2Response,
                    parse_obj_as(
                        type_=CreateModelBundleV2Response,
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

    async def clone_model_bundle_with_changes_v2model_bundles_clone_with_changes_post(
        self,
        *,
        original_model_bundle_id: str,
        new_app_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateModelBundleV2Response]:
        """
        Creates a ModelBundle by cloning an existing one and then applying changes on top.

        Parameters
        ----------
        original_model_bundle_id : str

        new_app_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateModelBundleV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/model-bundles/clone-with-changes",
            method="POST",
            json={
                "original_model_bundle_id": original_model_bundle_id,
                "new_app_config": new_app_config,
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
                    CreateModelBundleV2Response,
                    parse_obj_as(
                        type_=CreateModelBundleV2Response,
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

    async def get_latest_model_bundle_v2model_bundles_latest_get(
        self, *, model_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelBundleV2Response]:
        """
        Gets the latest Model Bundle with the given name owned by the current owner.

        Parameters
        ----------
        model_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelBundleV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/model-bundles/latest",
            method="GET",
            params={
                "model_name": model_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV2Response,
                    parse_obj_as(
                        type_=ModelBundleV2Response,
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

    async def get_model_bundle_v2model_bundles_model_bundle_id_get(
        self, model_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelBundleV2Response]:
        """
        Gets the details for a given ModelBundle owned by the current owner.

        Parameters
        ----------
        model_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelBundleV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/model-bundles/{encode_path_param(model_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelBundleV2Response,
                    parse_obj_as(
                        type_=ModelBundleV2Response,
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

    async def list_model_endpoints_v1model_endpoints_get(
        self,
        *,
        name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelEndpointOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListModelEndpointsV1Response]:
        """
        Lists the Models owned by the current owner.

        Parameters
        ----------
        name : typing.Optional[str]

        order_by : typing.Optional[ModelEndpointOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListModelEndpointsV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-endpoints",
            method="GET",
            params={
                "name": name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListModelEndpointsV1Response,
                    parse_obj_as(
                        type_=ListModelEndpointsV1Response,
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

    async def create_model_endpoint_v1model_endpoints_post(
        self,
        *,
        name: str,
        model_bundle_id: str,
        endpoint_type: ModelEndpointType,
        metadata: typing.Dict[str, typing.Any],
        cpus: CreateModelEndpointV1RequestCpus,
        gpus: int,
        memory: CreateModelEndpointV1RequestMemory,
        storage: CreateModelEndpointV1RequestStorage,
        min_workers: int,
        max_workers: int,
        per_worker: int,
        labels: typing.Dict[str, str],
        post_inference_hooks: typing.Optional[typing.Sequence[str]] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        optimize_costs: typing.Optional[bool] = OMIT,
        concurrent_requests_per_worker: typing.Optional[int] = OMIT,
        forwarder_max_concurrency: typing.Optional[int] = OMIT,
        prewarm: typing.Optional[bool] = OMIT,
        high_priority: typing.Optional[bool] = OMIT,
        billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_callback_url: typing.Optional[str] = OMIT,
        default_callback_auth: typing.Optional[CallbackAuth] = OMIT,
        public_inference: typing.Optional[bool] = OMIT,
        queue_message_timeout_seconds: typing.Optional[int] = OMIT,
        task_expires_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateModelEndpointV1Response]:
        """
        Creates a Model for the current user.

        Parameters
        ----------
        name : str

        model_bundle_id : str

        endpoint_type : ModelEndpointType

        metadata : typing.Dict[str, typing.Any]

        cpus : CreateModelEndpointV1RequestCpus

        gpus : int

        memory : CreateModelEndpointV1RequestMemory

        storage : CreateModelEndpointV1RequestStorage

        min_workers : int

        max_workers : int

        per_worker : int

        labels : typing.Dict[str, str]

        post_inference_hooks : typing.Optional[typing.Sequence[str]]

        gpu_type : typing.Optional[GpuType]

        nodes_per_worker : typing.Optional[int]

        optimize_costs : typing.Optional[bool]

        concurrent_requests_per_worker : typing.Optional[int]

        forwarder_max_concurrency : typing.Optional[int]
            Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.

        prewarm : typing.Optional[bool]

        high_priority : typing.Optional[bool]

        billing_tags : typing.Optional[typing.Dict[str, typing.Any]]

        default_callback_url : typing.Optional[str]

        default_callback_auth : typing.Optional[CallbackAuth]

        public_inference : typing.Optional[bool]

        queue_message_timeout_seconds : typing.Optional[int]
            For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.

        task_expires_seconds : typing.Optional[int]
            For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-endpoints",
            method="POST",
            json={
                "name": name,
                "model_bundle_id": model_bundle_id,
                "endpoint_type": endpoint_type,
                "metadata": metadata,
                "post_inference_hooks": post_inference_hooks,
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=CreateModelEndpointV1RequestCpus, direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=CreateModelEndpointV1RequestMemory, direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=CreateModelEndpointV1RequestStorage, direction="write"
                ),
                "nodes_per_worker": nodes_per_worker,
                "optimize_costs": optimize_costs,
                "min_workers": min_workers,
                "max_workers": max_workers,
                "per_worker": per_worker,
                "concurrent_requests_per_worker": concurrent_requests_per_worker,
                "forwarder_max_concurrency": forwarder_max_concurrency,
                "labels": labels,
                "prewarm": prewarm,
                "high_priority": high_priority,
                "billing_tags": billing_tags,
                "default_callback_url": default_callback_url,
                "default_callback_auth": convert_and_respect_annotation_metadata(
                    object_=default_callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "public_inference": public_inference,
                "queue_message_timeout_seconds": queue_message_timeout_seconds,
                "task_expires_seconds": task_expires_seconds,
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
                    CreateModelEndpointV1Response,
                    parse_obj_as(
                        type_=CreateModelEndpointV1Response,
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

    async def get_model_endpoint_v1model_endpoints_model_endpoint_id_get(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetModelEndpointV1Response]:
        """
        Describe the Model endpoint with given ID.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetModelEndpointV1Response,
                    parse_obj_as(
                        type_=GetModelEndpointV1Response,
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

    async def update_model_endpoint_v1model_endpoints_model_endpoint_id_put(
        self,
        model_endpoint_id: str,
        *,
        model_bundle_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        post_inference_hooks: typing.Optional[typing.Sequence[str]] = OMIT,
        cpus: typing.Optional[UpdateModelEndpointV1RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[UpdateModelEndpointV1RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[UpdateModelEndpointV1RequestStorage] = OMIT,
        optimize_costs: typing.Optional[bool] = OMIT,
        min_workers: typing.Optional[int] = OMIT,
        max_workers: typing.Optional[int] = OMIT,
        per_worker: typing.Optional[int] = OMIT,
        concurrent_requests_per_worker: typing.Optional[int] = OMIT,
        forwarder_max_concurrency: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        prewarm: typing.Optional[bool] = OMIT,
        high_priority: typing.Optional[bool] = OMIT,
        billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_callback_url: typing.Optional[str] = OMIT,
        default_callback_auth: typing.Optional[CallbackAuth] = OMIT,
        public_inference: typing.Optional[bool] = OMIT,
        queue_message_timeout_seconds: typing.Optional[int] = OMIT,
        task_expires_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateModelEndpointV1Response]:
        """
        Updates the Model endpoint.

        Parameters
        ----------
        model_endpoint_id : str

        model_bundle_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        post_inference_hooks : typing.Optional[typing.Sequence[str]]

        cpus : typing.Optional[UpdateModelEndpointV1RequestCpus]

        gpus : typing.Optional[int]

        memory : typing.Optional[UpdateModelEndpointV1RequestMemory]

        gpu_type : typing.Optional[GpuType]

        storage : typing.Optional[UpdateModelEndpointV1RequestStorage]

        optimize_costs : typing.Optional[bool]

        min_workers : typing.Optional[int]

        max_workers : typing.Optional[int]

        per_worker : typing.Optional[int]

        concurrent_requests_per_worker : typing.Optional[int]

        forwarder_max_concurrency : typing.Optional[int]
            Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.

        labels : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        prewarm : typing.Optional[bool]

        high_priority : typing.Optional[bool]

        billing_tags : typing.Optional[typing.Dict[str, typing.Any]]

        default_callback_url : typing.Optional[str]

        default_callback_auth : typing.Optional[CallbackAuth]

        public_inference : typing.Optional[bool]

        queue_message_timeout_seconds : typing.Optional[int]
            For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.

        task_expires_seconds : typing.Optional[int]
            For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="PUT",
            json={
                "model_bundle_id": model_bundle_id,
                "metadata": metadata,
                "post_inference_hooks": post_inference_hooks,
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[UpdateModelEndpointV1RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[UpdateModelEndpointV1RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=typing.Optional[UpdateModelEndpointV1RequestStorage], direction="write"
                ),
                "optimize_costs": optimize_costs,
                "min_workers": min_workers,
                "max_workers": max_workers,
                "per_worker": per_worker,
                "concurrent_requests_per_worker": concurrent_requests_per_worker,
                "forwarder_max_concurrency": forwarder_max_concurrency,
                "labels": labels,
                "prewarm": prewarm,
                "high_priority": high_priority,
                "billing_tags": billing_tags,
                "default_callback_url": default_callback_url,
                "default_callback_auth": convert_and_respect_annotation_metadata(
                    object_=default_callback_auth, annotation=CallbackAuth, direction="write"
                ),
                "public_inference": public_inference,
                "queue_message_timeout_seconds": queue_message_timeout_seconds,
                "task_expires_seconds": task_expires_seconds,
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
                    UpdateModelEndpointV1Response,
                    parse_obj_as(
                        type_=UpdateModelEndpointV1Response,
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

    async def delete_model_endpoint_v1model_endpoints_model_endpoint_id_delete(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteModelEndpointV1Response]:
        """
        Lists the Models owned by the current owner.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteModelEndpointV1Response,
                    parse_obj_as(
                        type_=DeleteModelEndpointV1Response,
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

    async def restart_model_endpoint_v1model_endpoints_model_endpoint_id_restart_post(
        self, model_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RestartModelEndpointV1Response]:
        """
        Restarts the Model endpoint.

        Parameters
        ----------
        model_endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RestartModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/model-endpoints/{encode_path_param(model_endpoint_id)}/restart",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RestartModelEndpointV1Response,
                    parse_obj_as(
                        type_=RestartModelEndpointV1Response,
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

    async def get_model_endpoints_schema_v1model_endpoints_schema_json_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Lists the schemas of the Model Endpoints owned by the current owner.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-endpoints-schema.json",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_model_endpoints_api_v1model_endpoints_api_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Shows the API of the Model Endpoints owned by the current owner.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/model-endpoints-api",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_docker_image_batch_job_model_bundles_v1docker_image_batch_job_bundles_get(
        self,
        *,
        bundle_name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelBundleOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListDockerImageBatchJobBundleV1Response]:
        """
        Lists docker image batch job bundles owned by current owner

        Parameters
        ----------
        bundle_name : typing.Optional[str]

        order_by : typing.Optional[ModelBundleOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListDockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles",
            method="GET",
            params={
                "bundle_name": bundle_name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=ListDockerImageBatchJobBundleV1Response,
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

    async def create_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_post(
        self,
        *,
        name: str,
        image_repository: str,
        image_tag: str,
        command: typing.Sequence[str],
        env: typing.Optional[typing.Dict[str, str]] = OMIT,
        mount_location: typing.Optional[str] = OMIT,
        resource_requests: typing.Optional[CreateDockerImageBatchJobResourceRequests] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateDockerImageBatchJobBundleV1Response]:
        """
        Creates a docker iamge batch job bundle

        Parameters
        ----------
        name : str

        image_repository : str

        image_tag : str

        command : typing.Sequence[str]

        env : typing.Optional[typing.Dict[str, str]]

        mount_location : typing.Optional[str]

        resource_requests : typing.Optional[CreateDockerImageBatchJobResourceRequests]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateDockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles",
            method="POST",
            json={
                "name": name,
                "image_repository": image_repository,
                "image_tag": image_tag,
                "command": command,
                "env": env,
                "mount_location": mount_location,
                "resource_requests": convert_and_respect_annotation_metadata(
                    object_=resource_requests, annotation=CreateDockerImageBatchJobResourceRequests, direction="write"
                ),
                "public": public,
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
                    CreateDockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=CreateDockerImageBatchJobBundleV1Response,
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

    async def get_latest_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_latest_get(
        self, *, bundle_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DockerImageBatchJobBundleV1Response]:
        """
        Gets latest Docker Image Batch Job Bundle with given name owned by the current owner

        Parameters
        ----------
        bundle_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/docker-image-batch-job-bundles/latest",
            method="GET",
            params={
                "bundle_name": bundle_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=DockerImageBatchJobBundleV1Response,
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

    async def get_docker_image_batch_job_model_bundle_v1docker_image_batch_job_bundles_docker_image_batch_job_bundle_id_get(
        self, docker_image_batch_job_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DockerImageBatchJobBundleV1Response]:
        """
        Get details for a given DockerImageBatchJobBundle owned by the current owner

        Parameters
        ----------
        docker_image_batch_job_bundle_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DockerImageBatchJobBundleV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/docker-image-batch-job-bundles/{encode_path_param(docker_image_batch_job_bundle_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DockerImageBatchJobBundleV1Response,
                    parse_obj_as(
                        type_=DockerImageBatchJobBundleV1Response,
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

    async def list_model_endpoints_v1llm_model_endpoints_get(
        self,
        *,
        name: typing.Optional[str] = None,
        order_by: typing.Optional[ModelEndpointOrderBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListLlmModelEndpointsV1Response]:
        """
        Lists the LLM model endpoints owned by the current owner, plus all public_inference LLMs.

        Parameters
        ----------
        name : typing.Optional[str]

        order_by : typing.Optional[ModelEndpointOrderBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListLlmModelEndpointsV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints",
            method="GET",
            params={
                "name": name,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListLlmModelEndpointsV1Response,
                    parse_obj_as(
                        type_=ListLlmModelEndpointsV1Response,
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

    async def create_model_endpoint_v1llm_model_endpoints_post(
        self, *, request: CreateLlmModelEndpointV1Request, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreateLlmModelEndpointV1Response]:
        """
        Parameters
        ----------
        request : CreateLlmModelEndpointV1Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateLlmModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateLlmModelEndpointV1Request, direction="write"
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
                    CreateLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=CreateLlmModelEndpointV1Response,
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

    async def get_model_endpoint_v1llm_model_endpoints_model_endpoint_name_get(
        self, model_endpoint_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetLlmModelEndpointV1Response]:
        """
        Describe the LLM Model endpoint with given name.

        Parameters
        ----------
        model_endpoint_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetLlmModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=GetLlmModelEndpointV1Response,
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

    async def update_model_endpoint_v1llm_model_endpoints_model_endpoint_name_put(
        self,
        model_endpoint_name: str,
        *,
        request: UpdateLlmModelEndpointV1Request,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateLlmModelEndpointV1Response]:
        """
        Updates an LLM endpoint for the current user.

        Parameters
        ----------
        model_endpoint_name : str

        request : UpdateLlmModelEndpointV1Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateLlmModelEndpointV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateLlmModelEndpointV1Request, direction="write"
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
                    UpdateLlmModelEndpointV1Response,
                    parse_obj_as(
                        type_=UpdateLlmModelEndpointV1Response,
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

    async def delete_llm_model_endpoint_v1llm_model_endpoints_model_endpoint_name_delete(
        self, model_endpoint_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteLlmEndpointResponse]:
        """
        Parameters
        ----------
        model_endpoint_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteLlmEndpointResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/model-endpoints/{encode_path_param(model_endpoint_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteLlmEndpointResponse,
                    parse_obj_as(
                        type_=DeleteLlmEndpointResponse,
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

    async def create_completion_sync_task_v1llm_completions_sync_post(
        self,
        *,
        model_endpoint_name: str,
        prompt: str,
        max_new_tokens: int,
        temperature: float,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        return_token_log_probs: typing.Optional[bool] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CompletionSyncV1Response]:
        """
        Runs a sync prompt completion on an LLM.

        Parameters
        ----------
        model_endpoint_name : str

        prompt : str

        max_new_tokens : int

        temperature : float

        stop_sequences : typing.Optional[typing.Sequence[str]]

        return_token_log_probs : typing.Optional[bool]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        top_k : typing.Optional[int]

        top_p : typing.Optional[float]

        include_stop_str_in_output : typing.Optional[bool]

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]

        guided_regex : typing.Optional[str]

        guided_choice : typing.Optional[typing.Sequence[str]]

        guided_grammar : typing.Optional[str]

        skip_special_tokens : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CompletionSyncV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/completions-sync",
            method="POST",
            params={
                "model_endpoint_name": model_endpoint_name,
            },
            json={
                "prompt": prompt,
                "max_new_tokens": max_new_tokens,
                "temperature": temperature,
                "stop_sequences": stop_sequences,
                "return_token_log_probs": return_token_log_probs,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "top_k": top_k,
                "top_p": top_p,
                "include_stop_str_in_output": include_stop_str_in_output,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "skip_special_tokens": skip_special_tokens,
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
                    CompletionSyncV1Response,
                    parse_obj_as(
                        type_=CompletionSyncV1Response,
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

    async def create_completion_stream_task_v1llm_completions_stream_post(
        self,
        *,
        model_endpoint_name: str,
        prompt: str,
        max_new_tokens: int,
        temperature: float,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        return_token_log_probs: typing.Optional[bool] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CompletionStreamV1Response]:
        """
        Runs a stream prompt completion on an LLM.

        Parameters
        ----------
        model_endpoint_name : str

        prompt : str

        max_new_tokens : int

        temperature : float

        stop_sequences : typing.Optional[typing.Sequence[str]]

        return_token_log_probs : typing.Optional[bool]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        top_k : typing.Optional[int]

        top_p : typing.Optional[float]

        include_stop_str_in_output : typing.Optional[bool]

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]

        guided_regex : typing.Optional[str]

        guided_choice : typing.Optional[typing.Sequence[str]]

        guided_grammar : typing.Optional[str]

        skip_special_tokens : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CompletionStreamV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/completions-stream",
            method="POST",
            params={
                "model_endpoint_name": model_endpoint_name,
            },
            json={
                "prompt": prompt,
                "max_new_tokens": max_new_tokens,
                "temperature": temperature,
                "stop_sequences": stop_sequences,
                "return_token_log_probs": return_token_log_probs,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "top_k": top_k,
                "top_p": top_p,
                "include_stop_str_in_output": include_stop_str_in_output,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "skip_special_tokens": skip_special_tokens,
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
                    CompletionStreamV1Response,
                    parse_obj_as(
                        type_=CompletionStreamV1Response,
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

    async def list_fine_tunes_v1llm_fine_tunes_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListFineTunesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListFineTunesResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/fine-tunes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFineTunesResponse,
                    parse_obj_as(
                        type_=ListFineTunesResponse,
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

    async def create_fine_tune_v1llm_fine_tunes_post(
        self,
        *,
        model: str,
        training_file: str,
        hyperparameters: typing.Dict[str, CreateFineTuneRequestHyperparametersValue],
        validation_file: typing.Optional[str] = OMIT,
        suffix: typing.Optional[str] = OMIT,
        wandb_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateFineTuneResponse]:
        """
        Parameters
        ----------
        model : str

        training_file : str

        hyperparameters : typing.Dict[str, CreateFineTuneRequestHyperparametersValue]

        validation_file : typing.Optional[str]

        suffix : typing.Optional[str]

        wandb_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateFineTuneResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/fine-tunes",
            method="POST",
            json={
                "model": model,
                "training_file": training_file,
                "validation_file": validation_file,
                "hyperparameters": convert_and_respect_annotation_metadata(
                    object_=hyperparameters,
                    annotation=typing.Dict[str, CreateFineTuneRequestHyperparametersValue],
                    direction="write",
                ),
                "suffix": suffix,
                "wandb_config": wandb_config,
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
                    CreateFineTuneResponse,
                    parse_obj_as(
                        type_=CreateFineTuneResponse,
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

    async def get_fine_tune_v1llm_fine_tunes_fine_tune_id_get(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFineTuneResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFineTuneResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFineTuneResponse,
                    parse_obj_as(
                        type_=GetFineTuneResponse,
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

    async def cancel_fine_tune_v1llm_fine_tunes_fine_tune_id_cancel_put(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelFineTuneResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelFineTuneResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}/cancel",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelFineTuneResponse,
                    parse_obj_as(
                        type_=CancelFineTuneResponse,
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

    async def get_fine_tune_events_v1llm_fine_tunes_fine_tune_id_events_get(
        self, fine_tune_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFineTuneEventsResponse]:
        """
        Parameters
        ----------
        fine_tune_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFineTuneEventsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/llm/fine-tunes/{encode_path_param(fine_tune_id)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFineTuneEventsResponse,
                    parse_obj_as(
                        type_=GetFineTuneEventsResponse,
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

    async def download_model_endpoint_v1llm_model_endpoints_download_post(
        self,
        *,
        model_name: str,
        download_format: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ModelDownloadResponse]:
        """
        Parameters
        ----------
        model_name : str
            Name of the fine tuned model

        download_format : typing.Optional[str]
            Format that you want the downloaded urls to be compatible with. Currently only supports hugging_face

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelDownloadResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/model-endpoints/download",
            method="POST",
            json={
                "model_name": model_name,
                "download_format": download_format,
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
                    ModelDownloadResponse,
                    parse_obj_as(
                        type_=ModelDownloadResponse,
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

    async def create_batch_completions_v1llm_batch_completions_post(
        self,
        *,
        output_data_path: str,
        model_config: CreateBatchCompletionsV1ModelConfig,
        input_data_path: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        data_parallelism: typing.Optional[int] = OMIT,
        max_runtime_sec: typing.Optional[int] = OMIT,
        priority: typing.Optional[str] = OMIT,
        tool_config: typing.Optional[ToolConfig] = OMIT,
        cpus: typing.Optional[CreateBatchCompletionsV1RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[CreateBatchCompletionsV1RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[CreateBatchCompletionsV1RequestStorage] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        content: typing.Optional[CreateBatchCompletionsV1RequestContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateBatchCompletionsV1Response]:
        """
        Parameters
        ----------
        output_data_path : str
            Path to the output file. The output file will be a JSON file of type List[CompletionOutput].

        model_config : CreateBatchCompletionsV1ModelConfig

        input_data_path : typing.Optional[str]
            Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        labels : typing.Optional[typing.Dict[str, str]]
            Labels to attach to the batch inference job.

        data_parallelism : typing.Optional[int]
            Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.

        max_runtime_sec : typing.Optional[int]
            Maximum runtime of the batch inference in seconds. Default to one day.

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        tool_config : typing.Optional[ToolConfig]

            Configuration for tool use.
            NOTE: this config is highly experimental and signature will change significantly in future iterations.

        cpus : typing.Optional[CreateBatchCompletionsV1RequestCpus]
            CPUs to use for the batch inference.

        gpus : typing.Optional[int]
            Number of GPUs to use for the batch inference.

        memory : typing.Optional[CreateBatchCompletionsV1RequestMemory]
            Amount of memory to use for the batch inference.

        gpu_type : typing.Optional[GpuType]
            GPU type to use for the batch inference.

        storage : typing.Optional[CreateBatchCompletionsV1RequestStorage]
            Storage to use for the batch inference.

        nodes_per_worker : typing.Optional[int]
            Number of nodes per worker for the batch inference.

        content : typing.Optional[CreateBatchCompletionsV1RequestContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateBatchCompletionsV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/llm/batch-completions",
            method="POST",
            json={
                "input_data_path": input_data_path,
                "output_data_path": output_data_path,
                "labels": labels,
                "data_parallelism": data_parallelism,
                "max_runtime_sec": max_runtime_sec,
                "priority": priority,
                "tool_config": convert_and_respect_annotation_metadata(
                    object_=tool_config, annotation=ToolConfig, direction="write"
                ),
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[CreateBatchCompletionsV1RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[CreateBatchCompletionsV1RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage,
                    annotation=typing.Optional[CreateBatchCompletionsV1RequestStorage],
                    direction="write",
                ),
                "nodes_per_worker": nodes_per_worker,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=CreateBatchCompletionsV1RequestContent, direction="write"
                ),
                "model_config": convert_and_respect_annotation_metadata(
                    object_=model_config, annotation=CreateBatchCompletionsV1ModelConfig, direction="write"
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
                    CreateBatchCompletionsV1Response,
                    parse_obj_as(
                        type_=CreateBatchCompletionsV1Response,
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

    async def list_files_v1files_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListFilesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListFilesResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/files",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFilesResponse,
                    parse_obj_as(
                        type_=ListFilesResponse,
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

    async def upload_file_v1files_post(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UploadFileResponse]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/files",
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
                    UploadFileResponse,
                    parse_obj_as(
                        type_=UploadFileResponse,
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

    async def get_file_v1files_file_id_get(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFileResponse]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileResponse,
                    parse_obj_as(
                        type_=GetFileResponse,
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

    async def delete_file_v1files_file_id_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteFileResponse]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteFileResponse,
                    parse_obj_as(
                        type_=DeleteFileResponse,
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

    async def get_file_content_v1files_file_id_content_get(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFileContentResponse]:
        """
        Describe the LLM Model endpoint with given name.

        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFileContentResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/files/{encode_path_param(file_id)}/content",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileContentResponse,
                    parse_obj_as(
                        type_=GetFileContentResponse,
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

    async def list_triggers_v1triggers_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListTriggersV1Response]:
        """
        Lists descriptions of all triggers

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListTriggersV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/triggers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTriggersV1Response,
                    parse_obj_as(
                        type_=ListTriggersV1Response,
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

    async def create_trigger_v1triggers_post(
        self,
        *,
        name: str,
        cron_schedule: str,
        bundle_id: str,
        default_job_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_job_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateTriggerV1Response]:
        """
        Creates and runs a trigger

        Parameters
        ----------
        name : str

        cron_schedule : str

        bundle_id : str

        default_job_config : typing.Optional[typing.Dict[str, typing.Any]]

        default_job_metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateTriggerV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/triggers",
            method="POST",
            json={
                "name": name,
                "cron_schedule": cron_schedule,
                "bundle_id": bundle_id,
                "default_job_config": default_job_config,
                "default_job_metadata": default_job_metadata,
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
                    CreateTriggerV1Response,
                    parse_obj_as(
                        type_=CreateTriggerV1Response,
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

    async def get_trigger_v1triggers_trigger_id_get(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetTriggerV1Response]:
        """
        Describes the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetTriggerV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTriggerV1Response,
                    parse_obj_as(
                        type_=GetTriggerV1Response,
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

    async def update_trigger_v1triggers_trigger_id_put(
        self,
        trigger_id: str,
        *,
        cron_schedule: typing.Optional[str] = OMIT,
        suspend: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateTriggerV1Response]:
        """
        Updates the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        cron_schedule : typing.Optional[str]

        suspend : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateTriggerV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="PUT",
            json={
                "cron_schedule": cron_schedule,
                "suspend": suspend,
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
                    UpdateTriggerV1Response,
                    parse_obj_as(
                        type_=UpdateTriggerV1Response,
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

    async def delete_trigger_v1triggers_trigger_id_delete(
        self, trigger_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteTriggerV1Response]:
        """
        Deletes the trigger with the given ID

        Parameters
        ----------
        trigger_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteTriggerV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/triggers/{encode_path_param(trigger_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteTriggerV1Response,
                    parse_obj_as(
                        type_=DeleteTriggerV1Response,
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

    async def batch_completions_v2batch_completions_post(
        self,
        *,
        output_data_path: str,
        model_config: BatchCompletionsModelConfig,
        input_data_path: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        data_parallelism: typing.Optional[int] = OMIT,
        max_runtime_sec: typing.Optional[int] = OMIT,
        priority: typing.Optional[str] = OMIT,
        tool_config: typing.Optional[ToolConfig] = OMIT,
        cpus: typing.Optional[CreateBatchCompletionsV2RequestCpus] = OMIT,
        gpus: typing.Optional[int] = OMIT,
        memory: typing.Optional[CreateBatchCompletionsV2RequestMemory] = OMIT,
        gpu_type: typing.Optional[GpuType] = OMIT,
        storage: typing.Optional[CreateBatchCompletionsV2RequestStorage] = OMIT,
        nodes_per_worker: typing.Optional[int] = OMIT,
        content: typing.Optional[CreateBatchCompletionsV2RequestContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchCompletionsJob]:
        """
        Parameters
        ----------
        output_data_path : str
            Path to the output file. The output file will be a JSON file of type List[CompletionOutput].

        model_config : BatchCompletionsModelConfig
            Model configuration for the batch inference. Hardware configurations are inferred.

        input_data_path : typing.Optional[str]
            Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        labels : typing.Optional[typing.Dict[str, str]]
            Labels to attach to the batch inference job.

        data_parallelism : typing.Optional[int]
            Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.

        max_runtime_sec : typing.Optional[int]
            Maximum runtime of the batch inference in seconds. Default to one day.

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        tool_config : typing.Optional[ToolConfig]

            Configuration for tool use.
            NOTE: this config is highly experimental and signature will change significantly in future iterations.

        cpus : typing.Optional[CreateBatchCompletionsV2RequestCpus]
            CPUs to use for the batch inference.

        gpus : typing.Optional[int]
            Number of GPUs to use for the batch inference.

        memory : typing.Optional[CreateBatchCompletionsV2RequestMemory]
            Amount of memory to use for the batch inference.

        gpu_type : typing.Optional[GpuType]
            GPU type to use for the batch inference.

        storage : typing.Optional[CreateBatchCompletionsV2RequestStorage]
            Storage to use for the batch inference.

        nodes_per_worker : typing.Optional[int]
            Number of nodes per worker for the batch inference.

        content : typing.Optional[CreateBatchCompletionsV2RequestContent]

            Either `input_data_path` or `content` needs to be provided.
            When input_data_path is provided, the input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchCompletionsJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/batch-completions",
            method="POST",
            json={
                "input_data_path": input_data_path,
                "output_data_path": output_data_path,
                "labels": labels,
                "data_parallelism": data_parallelism,
                "max_runtime_sec": max_runtime_sec,
                "priority": priority,
                "tool_config": convert_and_respect_annotation_metadata(
                    object_=tool_config, annotation=ToolConfig, direction="write"
                ),
                "cpus": convert_and_respect_annotation_metadata(
                    object_=cpus, annotation=typing.Optional[CreateBatchCompletionsV2RequestCpus], direction="write"
                ),
                "gpus": gpus,
                "memory": convert_and_respect_annotation_metadata(
                    object_=memory, annotation=typing.Optional[CreateBatchCompletionsV2RequestMemory], direction="write"
                ),
                "gpu_type": gpu_type,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage,
                    annotation=typing.Optional[CreateBatchCompletionsV2RequestStorage],
                    direction="write",
                ),
                "nodes_per_worker": nodes_per_worker,
                "content": convert_and_respect_annotation_metadata(
                    object_=content,
                    annotation=typing.Optional[CreateBatchCompletionsV2RequestContent],
                    direction="write",
                ),
                "model_config": convert_and_respect_annotation_metadata(
                    object_=model_config, annotation=BatchCompletionsModelConfig, direction="write"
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
                    BatchCompletionsJob,
                    parse_obj_as(
                        type_=BatchCompletionsJob,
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

    async def get_batch_completion_v2batch_completions_batch_completion_id_get(
        self, batch_completion_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetBatchCompletionV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetBatchCompletionV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBatchCompletionV2Response,
                    parse_obj_as(
                        type_=GetBatchCompletionV2Response,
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

    async def update_batch_completion_v2batch_completions_batch_completion_id_post(
        self,
        batch_completion_id: str,
        *,
        job_id: str,
        priority: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateBatchCompletionsV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        job_id : str
            ID of the batch completions job

        priority : typing.Optional[str]
            Priority of the batch inference job. Default to None.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateBatchCompletionsV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}",
            method="POST",
            json={
                "job_id": job_id,
                "priority": priority,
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
                    UpdateBatchCompletionsV2Response,
                    parse_obj_as(
                        type_=UpdateBatchCompletionsV2Response,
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

    async def cancel_batch_completion_v2batch_completions_batch_completion_id_actions_cancel_post(
        self, batch_completion_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelBatchCompletionsV2Response]:
        """
        Parameters
        ----------
        batch_completion_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelBatchCompletionsV2Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/batch-completions/{encode_path_param(batch_completion_id)}/actions/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelBatchCompletionsV2Response,
                    parse_obj_as(
                        type_=CancelBatchCompletionsV2Response,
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

    async def chat_completion_v2chat_completions_post(
        self,
        *,
        messages: typing.Sequence[ChatCompletionRequestMessage],
        model: str,
        best_of: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        use_beam_search: typing.Optional[bool] = OMIT,
        length_penalty: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        early_stopping: typing.Optional[bool] = OMIT,
        stop_token_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        ignore_eos: typing.Optional[bool] = OMIT,
        min_tokens: typing.Optional[int] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        spaces_between_special_tokens: typing.Optional[bool] = OMIT,
        echo: typing.Optional[bool] = OMIT,
        add_generation_prompt: typing.Optional[bool] = OMIT,
        continue_final_message: typing.Optional[bool] = OMIT,
        add_special_tokens: typing.Optional[bool] = OMIT,
        documents: typing.Optional[typing.Sequence[typing.Dict[str, str]]] = OMIT,
        chat_template: typing.Optional[str] = OMIT,
        chat_template_kwargs: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        guided_decoding_backend: typing.Optional[str] = OMIT,
        guided_whitespace_pattern: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        user: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[ServiceTier] = OMIT,
        modalities: typing.Optional[ResponseModalities] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        web_search_options: typing.Optional[WebSearchOptions] = OMIT,
        top_logprobs: typing.Optional[int] = OMIT,
        response_format: typing.Optional[ChatCompletionV2RequestResponseFormat] = OMIT,
        audio: typing.Optional[Audio2] = OMIT,
        store: typing.Optional[bool] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stop: typing.Optional[StopConfiguration] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[bool] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        prediction: typing.Optional[PredictionContent] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        tools: typing.Optional[typing.Sequence[ChatCompletionTool]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionToolChoiceOption] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        function_call: typing.Optional[ChatCompletionV2RequestFunctionCall] = OMIT,
        functions: typing.Optional[typing.Sequence[ChatCompletionFunctions]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChatCompletionV2ChatCompletionsPostResponse]:
        """
        Parameters
        ----------
        messages : typing.Sequence[ChatCompletionRequestMessage]
            A list of messages comprising the conversation so far. Depending on the
            [model](/docs/models) you use, different message types (modalities) are
            supported, like [text](/docs/guides/text-generation),
            [images](/docs/guides/vision), and [audio](/docs/guides/audio).

        model : str
            ID of the model to use.

        best_of : typing.Optional[int]
            Number of output sequences that are generated from the prompt.
                        From these `best_of` sequences, the top `n` sequences are returned.
                        `best_of` must be greater than or equal to `n`. This is treated as
                        the beam width when `use_beam_search` is True. By default, `best_of`
                        is set to `n`.

        top_k : typing.Optional[int]
            Controls the number of top tokens to consider. -1 means consider all tokens.

        min_p : typing.Optional[float]
            Float that represents the minimum probability for a token to be
                        considered, relative to the probability of the most likely token.
                        Must be in [0, 1]. Set to 0 to disable this.

        use_beam_search : typing.Optional[bool]
            Whether to use beam search for sampling.

        length_penalty : typing.Optional[float]
            Float that penalizes sequences based on their length.
                        Used in beam search.

        repetition_penalty : typing.Optional[float]
            Float that penalizes new tokens based on whether
                        they appear in the prompt and the generated text so far. Values > 1
                        encourage the model to use new tokens, while values < 1 encourage
                        the model to repeat tokens.

        early_stopping : typing.Optional[bool]
            Controls the stopping condition for beam search. It
                        accepts the following values: `True`, where the generation stops as
                        soon as there are `best_of` complete candidates; `False`, where an
                        heuristic is applied and the generation stops when is it very
                        unlikely to find better candidates; `"never"`, where the beam search
                        procedure only stops when there cannot be better candidates
                        (canonical beam search algorithm).

        stop_token_ids : typing.Optional[typing.Sequence[int]]
            List of tokens that stop the generation when they are
                        generated. The returned output will contain the stop tokens unless
                        the stop tokens are special tokens.

        include_stop_str_in_output : typing.Optional[bool]
            Whether to include the stop strings in
                        output text. Defaults to False.

        ignore_eos : typing.Optional[bool]
            Whether to ignore the EOS token and continue generating
                        tokens after the EOS token is generated.

        min_tokens : typing.Optional[int]
            Minimum number of tokens to generate per output sequence
                        before EOS or stop_token_ids can be generated

        skip_special_tokens : typing.Optional[bool]
            Whether to skip special tokens in the output. Only supported in vllm.

        spaces_between_special_tokens : typing.Optional[bool]
            Whether to add spaces between special tokens in the output. Only supported in vllm.

        echo : typing.Optional[bool]
            If true, the new message will be prepended with the last message if they belong to the same role.

        add_generation_prompt : typing.Optional[bool]
            If true, the generation prompt will be added to the chat template. This is a parameter used by chat template in tokenizer config of the model.

        continue_final_message : typing.Optional[bool]
            If this is set, the chat will be formatted so that the final message in the chat is open-ended, without any EOS tokens. The model will continue this message rather than starting a new one. This allows you to "prefill" part of the model's response for it. Cannot be used at the same time as `add_generation_prompt`.

        add_special_tokens : typing.Optional[bool]
            If true, special tokens (e.g. BOS) will be added to the prompt on top of what is added by the chat template. For most models, the chat template takes care of adding the special tokens so this should be set to false (as is the default).

        documents : typing.Optional[typing.Sequence[typing.Dict[str, str]]]
            A list of dicts representing documents that will be accessible to the model if it is performing RAG (retrieval-augmented generation). If the template does not support RAG, this argument will have no effect. We recommend that each document should be a dict containing "title" and "text" keys.

        chat_template : typing.Optional[str]
            A Jinja template to use for this conversion. As of transformers v4.44, default chat template is no longer allowed, so you must provide a chat template if the model's tokenizer does not define one and no override template is given

        chat_template_kwargs : typing.Optional[typing.Dict[str, typing.Any]]
            Additional kwargs to pass to the template renderer. Will be accessible by the chat template.

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]
            JSON schema for guided decoding. Only supported in vllm.

        guided_regex : typing.Optional[str]
            Regex for guided decoding. Only supported in vllm.

        guided_choice : typing.Optional[typing.Sequence[str]]
            Choices for guided decoding. Only supported in vllm.

        guided_grammar : typing.Optional[str]
            Context-free grammar for guided decoding. Only supported in vllm.

        guided_decoding_backend : typing.Optional[str]
            If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'

        guided_whitespace_pattern : typing.Optional[str]
            If specified, will override the default whitespace pattern for guided json decoding.

        priority : typing.Optional[int]
            The priority of the request (lower means earlier handling; default: 0). Any priority other than 0 will raise an error if the served model does not use priority scheduling.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling,
            where the model considers the results of the tokens with top_p probability
            mass. So 0.1 means only the tokens comprising the top 10% probability mass
            are considered.

            We generally recommend altering this or `temperature` but not both.

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        service_tier : typing.Optional[ServiceTier]

        modalities : typing.Optional[ResponseModalities]

        reasoning_effort : typing.Optional[ReasoningEffort]

        max_completion_tokens : typing.Optional[int]
            An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            their existing frequency in the text so far, decreasing the model's
            likelihood to repeat the same line verbatim.

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on
            whether they appear in the text so far, increasing the model's likelihood
            to talk about new topics.

        web_search_options : typing.Optional[WebSearchOptions]
            This tool searches the web for relevant results to use in a response.
            Learn more about the [web search tool](/docs/guides/tools-web-search?api-mode=chat).

        top_logprobs : typing.Optional[int]
            An integer between 0 and 20 specifying the number of most likely tokens to
            return at each token position, each with an associated log probability.
            `logprobs` must be set to `true` if this parameter is used.

        response_format : typing.Optional[ChatCompletionV2RequestResponseFormat]
            An object specifying the format that the model must output.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
            Structured Outputs which ensures the model will match your supplied JSON
            schema. Learn more in the [Structured Outputs
            guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables the older JSON mode, which
            ensures the message the model generates is valid JSON. Using `json_schema`
            is preferred for models that support it.

        audio : typing.Optional[Audio2]
            Parameters for audio output. Required when audio output is requested with
            `modalities: ["audio"]`. [Learn more](/docs/guides/audio).

        store : typing.Optional[bool]
            Whether or not to store the output of this chat completion request for
            use in our [model distillation](/docs/guides/distillation) or
            [evals](/docs/guides/evals) products.

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stop : typing.Optional[StopConfiguration]

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the
            tokenizer) to an associated bias value from -100 to 100. Mathematically,
            the bias is added to the logits generated by the model prior to sampling.
            The exact effect will vary per model, but values between -1 and 1 should
            decrease or increase likelihood of selection; values like -100 or 100
            should result in a ban or exclusive selection of the relevant token.

        logprobs : typing.Optional[bool]
            Whether to return log probabilities of the output tokens or not. If true,
            returns the log probabilities of each output token returned in the
            `content` of `message`.

        max_tokens : typing.Optional[int]
            The maximum number of [tokens](/tokenizer) that can be generated in the
            chat completion. This value can be used to control
            [costs](https://openai.com/api/pricing/) for text generated via API.

            This value is now deprecated in favor of `max_completion_tokens`, and is
            not compatible with [o-series models](/docs/guides/reasoning).

        n : typing.Optional[int]
            How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.

        prediction : typing.Optional[PredictionContent]
            Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
            which can greatly improve response times when large parts of the model
            response are known ahead of time. This is most common when you are
            regenerating a file with only minor changes to most of the content.

        seed : typing.Optional[int]
            This feature is in Beta.
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        tools : typing.Optional[typing.Sequence[ChatCompletionTool]]
            A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

        tool_choice : typing.Optional[ChatCompletionToolChoiceOption]

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        function_call : typing.Optional[ChatCompletionV2RequestFunctionCall]
            Deprecated in favor of `tool_choice`.

            Controls which (if any) function is called by the model.

            `none` means the model will not call a function and instead generates a
            message.

            `auto` means the model can pick between generating a message or calling a
            function.

            Specifying a particular function via `{"name": "my_function"}` forces the
            model to call that function.

            `none` is the default when no functions are present. `auto` is the default
            if functions are present.

        functions : typing.Optional[typing.Sequence[ChatCompletionFunctions]]
            Deprecated in favor of `tools`.

            A list of functions the model may generate JSON inputs for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChatCompletionV2ChatCompletionsPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/chat/completions",
            method="POST",
            json={
                "best_of": best_of,
                "top_k": top_k,
                "min_p": min_p,
                "use_beam_search": use_beam_search,
                "length_penalty": length_penalty,
                "repetition_penalty": repetition_penalty,
                "early_stopping": early_stopping,
                "stop_token_ids": stop_token_ids,
                "include_stop_str_in_output": include_stop_str_in_output,
                "ignore_eos": ignore_eos,
                "min_tokens": min_tokens,
                "skip_special_tokens": skip_special_tokens,
                "spaces_between_special_tokens": spaces_between_special_tokens,
                "echo": echo,
                "add_generation_prompt": add_generation_prompt,
                "continue_final_message": continue_final_message,
                "add_special_tokens": add_special_tokens,
                "documents": documents,
                "chat_template": chat_template,
                "chat_template_kwargs": chat_template_kwargs,
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "guided_decoding_backend": guided_decoding_backend,
                "guided_whitespace_pattern": guided_whitespace_pattern,
                "priority": priority,
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "user": user,
                "service_tier": service_tier,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatCompletionRequestMessage], direction="write"
                ),
                "model": model,
                "modalities": modalities,
                "reasoning_effort": reasoning_effort,
                "max_completion_tokens": max_completion_tokens,
                "frequency_penalty": frequency_penalty,
                "presence_penalty": presence_penalty,
                "web_search_options": convert_and_respect_annotation_metadata(
                    object_=web_search_options, annotation=WebSearchOptions, direction="write"
                ),
                "top_logprobs": top_logprobs,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[ChatCompletionV2RequestResponseFormat],
                    direction="write",
                ),
                "audio": convert_and_respect_annotation_metadata(object_=audio, annotation=Audio2, direction="write"),
                "store": store,
                "stream": stream,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[StopConfiguration], direction="write"
                ),
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "max_tokens": max_tokens,
                "n": n,
                "prediction": convert_and_respect_annotation_metadata(
                    object_=prediction, annotation=PredictionContent, direction="write"
                ),
                "seed": seed,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=ChatCompletionStreamOptions, direction="write"
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Optional[typing.Sequence[ChatCompletionTool]], direction="write"
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=ChatCompletionToolChoiceOption, direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "function_call": convert_and_respect_annotation_metadata(
                    object_=function_call,
                    annotation=typing.Optional[ChatCompletionV2RequestFunctionCall],
                    direction="write",
                ),
                "functions": convert_and_respect_annotation_metadata(
                    object_=functions,
                    annotation=typing.Optional[typing.Sequence[ChatCompletionFunctions]],
                    direction="write",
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
                    ChatCompletionV2ChatCompletionsPostResponse,
                    parse_obj_as(
                        type_=ChatCompletionV2ChatCompletionsPostResponse,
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

    async def completion_v2completions_post(
        self,
        *,
        model: str,
        best_of: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        use_beam_search: typing.Optional[bool] = OMIT,
        length_penalty: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        early_stopping: typing.Optional[bool] = OMIT,
        stop_token_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        include_stop_str_in_output: typing.Optional[bool] = OMIT,
        ignore_eos: typing.Optional[bool] = OMIT,
        min_tokens: typing.Optional[int] = OMIT,
        skip_special_tokens: typing.Optional[bool] = OMIT,
        spaces_between_special_tokens: typing.Optional[bool] = OMIT,
        add_special_tokens: typing.Optional[bool] = OMIT,
        response_format: typing.Optional[CompletionV2RequestResponseFormat] = OMIT,
        guided_json: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        guided_regex: typing.Optional[str] = OMIT,
        guided_choice: typing.Optional[typing.Sequence[str]] = OMIT,
        guided_grammar: typing.Optional[str] = OMIT,
        guided_decoding_backend: typing.Optional[str] = OMIT,
        guided_whitespace_pattern: typing.Optional[str] = OMIT,
        prompt: typing.Optional[CompletionV2RequestPrompt] = OMIT,
        echo: typing.Optional[bool] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        logit_bias: typing.Optional[typing.Dict[str, typing.Optional[int]]] = OMIT,
        logprobs: typing.Optional[int] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        n: typing.Optional[int] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stop: typing.Optional[StopConfiguration] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[ChatCompletionStreamOptions] = OMIT,
        suffix: typing.Optional[str] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CompletionV2CompletionsPostResponse]:
        """
        Parameters
        ----------
        model : str
            ID of the model to use.

        best_of : typing.Optional[int]
            Generates `best_of` completions server-side and returns the "best" (the one with the highest log probability per token). Results cannot be streamed.

            When used with `n`, `best_of` controls the number of candidate completions and `n` specifies how many to return – `best_of` must be greater than `n`.

            **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.

        top_k : typing.Optional[int]
            Controls the number of top tokens to consider. -1 means consider all tokens.

        min_p : typing.Optional[float]
            Float that represents the minimum probability for a token to be
                        considered, relative to the probability of the most likely token.
                        Must be in [0, 1]. Set to 0 to disable this.

        use_beam_search : typing.Optional[bool]
            Whether to use beam search for sampling.

        length_penalty : typing.Optional[float]
            Float that penalizes sequences based on their length.
                        Used in beam search.

        repetition_penalty : typing.Optional[float]
            Float that penalizes new tokens based on whether
                        they appear in the prompt and the generated text so far. Values > 1
                        encourage the model to use new tokens, while values < 1 encourage
                        the model to repeat tokens.

        early_stopping : typing.Optional[bool]
            Controls the stopping condition for beam search. It
                        accepts the following values: `True`, where the generation stops as
                        soon as there are `best_of` complete candidates; `False`, where an
                        heuristic is applied and the generation stops when is it very
                        unlikely to find better candidates; `"never"`, where the beam search
                        procedure only stops when there cannot be better candidates
                        (canonical beam search algorithm).

        stop_token_ids : typing.Optional[typing.Sequence[int]]
            List of tokens that stop the generation when they are
                        generated. The returned output will contain the stop tokens unless
                        the stop tokens are special tokens.

        include_stop_str_in_output : typing.Optional[bool]
            Whether to include the stop strings in output text.

        ignore_eos : typing.Optional[bool]
            Whether to ignore the EOS token and continue generating
                        tokens after the EOS token is generated.

        min_tokens : typing.Optional[int]
            Minimum number of tokens to generate per output sequence
                        before EOS or stop_token_ids can be generated

        skip_special_tokens : typing.Optional[bool]
            Whether to skip special tokens in the output. Only supported in vllm.

        spaces_between_special_tokens : typing.Optional[bool]
            Whether to add spaces between special tokens in the output. Only supported in vllm.

        add_special_tokens : typing.Optional[bool]
            If true (the default), special tokens (e.g. BOS) will be added to the prompt.

        response_format : typing.Optional[CompletionV2RequestResponseFormat]
            Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.

        guided_json : typing.Optional[typing.Dict[str, typing.Any]]
            JSON schema for guided decoding. Only supported in vllm.

        guided_regex : typing.Optional[str]
            Regex for guided decoding. Only supported in vllm.

        guided_choice : typing.Optional[typing.Sequence[str]]
            Choices for guided decoding. Only supported in vllm.

        guided_grammar : typing.Optional[str]
            Context-free grammar for guided decoding. Only supported in vllm.

        guided_decoding_backend : typing.Optional[str]
            If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'

        guided_whitespace_pattern : typing.Optional[str]
            If specified, will override the default whitespace pattern for guided json decoding.

        prompt : typing.Optional[CompletionV2RequestPrompt]
            The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.

            Note that <|endoftext|> is the document separator that the model sees during training, so if a prompt is not specified the model will generate as if from the beginning of a new document.

        echo : typing.Optional[bool]
            Echo back the prompt in addition to the completion

        frequency_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim.

            [See more information about frequency and presence penalties.](/docs/guides/text-generation)

        logit_bias : typing.Optional[typing.Dict[str, typing.Optional[int]]]
            Modify the likelihood of specified tokens appearing in the completion.

            Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this [tokenizer tool](/tokenizer?view=bpe) to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token.

            As an example, you can pass `{"50256": -100}` to prevent the <|endoftext|> token from being generated.

        logprobs : typing.Optional[int]
            Include the log probabilities on the `logprobs` most likely output tokens, as well the chosen tokens. For example, if `logprobs` is 5, the API will return a list of the 5 most likely tokens. The API will always return the `logprob` of the sampled token, so there may be up to `logprobs+1` elements in the response.

            The maximum value for `logprobs` is 5.

        max_tokens : typing.Optional[int]
            The maximum number of [tokens](/tokenizer) that can be generated in the completion.

            The token count of your prompt plus `max_tokens` cannot exceed the model's context length. [Example Python code](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken) for counting tokens.

        n : typing.Optional[int]
            How many completions to generate for each prompt.

            **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.

        presence_penalty : typing.Optional[float]
            Number between -2.0 and 2.0. Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics.

            [See more information about frequency and presence penalties.](/docs/guides/text-generation)

        seed : typing.Optional[int]
            If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.

            Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.

        stop : typing.Optional[StopConfiguration]

        stream : typing.Optional[bool]
            If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).

        stream_options : typing.Optional[ChatCompletionStreamOptions]

        suffix : typing.Optional[str]
            The suffix that comes after a completion of inserted text.

            This parameter is only supported for `gpt-3.5-turbo-instruct`.

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

            We generally recommend altering this or `top_p` but not both.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or `temperature` but not both.

        user : typing.Optional[str]
            A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CompletionV2CompletionsPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/completions",
            method="POST",
            json={
                "best_of": best_of,
                "top_k": top_k,
                "min_p": min_p,
                "use_beam_search": use_beam_search,
                "length_penalty": length_penalty,
                "repetition_penalty": repetition_penalty,
                "early_stopping": early_stopping,
                "stop_token_ids": stop_token_ids,
                "include_stop_str_in_output": include_stop_str_in_output,
                "ignore_eos": ignore_eos,
                "min_tokens": min_tokens,
                "skip_special_tokens": skip_special_tokens,
                "spaces_between_special_tokens": spaces_between_special_tokens,
                "add_special_tokens": add_special_tokens,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CompletionV2RequestResponseFormat],
                    direction="write",
                ),
                "guided_json": guided_json,
                "guided_regex": guided_regex,
                "guided_choice": guided_choice,
                "guided_grammar": guided_grammar,
                "guided_decoding_backend": guided_decoding_backend,
                "guided_whitespace_pattern": guided_whitespace_pattern,
                "model": model,
                "prompt": convert_and_respect_annotation_metadata(
                    object_=prompt, annotation=typing.Optional[CompletionV2RequestPrompt], direction="write"
                ),
                "echo": echo,
                "frequency_penalty": frequency_penalty,
                "logit_bias": logit_bias,
                "logprobs": logprobs,
                "max_tokens": max_tokens,
                "n": n,
                "presence_penalty": presence_penalty,
                "seed": seed,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[StopConfiguration], direction="write"
                ),
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=ChatCompletionStreamOptions, direction="write"
                ),
                "suffix": suffix,
                "temperature": temperature,
                "top_p": top_p,
                "user": user,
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
                    CompletionV2CompletionsPostResponse,
                    parse_obj_as(
                        type_=CompletionV2CompletionsPostResponse,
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

    async def healthcheck_healthcheck_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "healthcheck",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def healthcheck_healthz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "healthz",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def healthcheck_readyz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Returns 200 if the app is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "readyz",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
