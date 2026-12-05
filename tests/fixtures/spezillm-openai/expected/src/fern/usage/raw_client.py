

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.usage_response import UsageResponse
from .types.usage_audio_speeches_request_bucket_width import UsageAudioSpeechesRequestBucketWidth
from .types.usage_audio_speeches_request_group_by_item import UsageAudioSpeechesRequestGroupByItem
from .types.usage_audio_transcriptions_request_bucket_width import UsageAudioTranscriptionsRequestBucketWidth
from .types.usage_audio_transcriptions_request_group_by_item import UsageAudioTranscriptionsRequestGroupByItem
from .types.usage_code_interpreter_sessions_request_bucket_width import UsageCodeInterpreterSessionsRequestBucketWidth
from .types.usage_code_interpreter_sessions_request_group_by_item import UsageCodeInterpreterSessionsRequestGroupByItem
from .types.usage_completions_request_bucket_width import UsageCompletionsRequestBucketWidth
from .types.usage_completions_request_group_by_item import UsageCompletionsRequestGroupByItem
from .types.usage_costs_request_bucket_width import UsageCostsRequestBucketWidth
from .types.usage_costs_request_group_by_item import UsageCostsRequestGroupByItem
from .types.usage_embeddings_request_bucket_width import UsageEmbeddingsRequestBucketWidth
from .types.usage_embeddings_request_group_by_item import UsageEmbeddingsRequestGroupByItem
from .types.usage_images_request_bucket_width import UsageImagesRequestBucketWidth
from .types.usage_images_request_group_by_item import UsageImagesRequestGroupByItem
from .types.usage_images_request_sizes_item import UsageImagesRequestSizesItem
from .types.usage_images_request_sources_item import UsageImagesRequestSourcesItem
from .types.usage_moderations_request_bucket_width import UsageModerationsRequestBucketWidth
from .types.usage_moderations_request_group_by_item import UsageModerationsRequestGroupByItem
from .types.usage_vector_stores_request_bucket_width import UsageVectorStoresRequestBucketWidth
from .types.usage_vector_stores_request_group_by_item import UsageVectorStoresRequestGroupByItem
from pydantic import ValidationError


class RawUsageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def costs(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCostsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageCostsRequestGroupByItem, typing.Sequence[UsageCostsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCostsRequestBucketWidth]
            Width of each time bucket in response. Currently only `1d` is supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only costs for these projects.

        group_by : typing.Optional[typing.Union[UsageCostsRequestGroupByItem, typing.Sequence[UsageCostsRequestGroupByItem]]]
            Group the costs by the specified fields. Support fields include `project_id`, `line_item` and any combination of them.

        limit : typing.Optional[int]
            A limit on the number of buckets to be returned. Limit can range between 1 and 180, and the default is 7.

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Costs data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/costs",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def audio_speeches(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageAudioSpeechesRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageAudioSpeechesRequestGroupByItem, typing.Sequence[UsageAudioSpeechesRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageAudioSpeechesRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageAudioSpeechesRequestGroupByItem, typing.Sequence[UsageAudioSpeechesRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/audio_speeches",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def audio_transcriptions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageAudioTranscriptionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[
                UsageAudioTranscriptionsRequestGroupByItem, typing.Sequence[UsageAudioTranscriptionsRequestGroupByItem]
            ]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageAudioTranscriptionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageAudioTranscriptionsRequestGroupByItem, typing.Sequence[UsageAudioTranscriptionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/audio_transcriptions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def code_interpreter_sessions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCodeInterpreterSessionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[
                UsageCodeInterpreterSessionsRequestGroupByItem,
                typing.Sequence[UsageCodeInterpreterSessionsRequestGroupByItem],
            ]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCodeInterpreterSessionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        group_by : typing.Optional[typing.Union[UsageCodeInterpreterSessionsRequestGroupByItem, typing.Sequence[UsageCodeInterpreterSessionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/code_interpreter_sessions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def completions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCompletionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        batch: typing.Optional[bool] = None,
        group_by: typing.Optional[
            typing.Union[UsageCompletionsRequestGroupByItem, typing.Sequence[UsageCompletionsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCompletionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        batch : typing.Optional[bool]
            If `true`, return batch jobs only. If `false`, return non-batch jobs only. By default, return both.

        group_by : typing.Optional[typing.Union[UsageCompletionsRequestGroupByItem, typing.Sequence[UsageCompletionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `batch` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/completions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "batch": batch,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def embeddings(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageEmbeddingsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageEmbeddingsRequestGroupByItem, typing.Sequence[UsageEmbeddingsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageEmbeddingsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageEmbeddingsRequestGroupByItem, typing.Sequence[UsageEmbeddingsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/embeddings",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def images(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageImagesRequestBucketWidth] = None,
        sources: typing.Optional[
            typing.Union[UsageImagesRequestSourcesItem, typing.Sequence[UsageImagesRequestSourcesItem]]
        ] = None,
        sizes: typing.Optional[
            typing.Union[UsageImagesRequestSizesItem, typing.Sequence[UsageImagesRequestSizesItem]]
        ] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageImagesRequestGroupByItem, typing.Sequence[UsageImagesRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageImagesRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        sources : typing.Optional[typing.Union[UsageImagesRequestSourcesItem, typing.Sequence[UsageImagesRequestSourcesItem]]]
            Return only usages for these sources. Possible values are `image.generation`, `image.edit`, `image.variation` or any combination of them.

        sizes : typing.Optional[typing.Union[UsageImagesRequestSizesItem, typing.Sequence[UsageImagesRequestSizesItem]]]
            Return only usages for these image sizes. Possible values are `256x256`, `512x512`, `1024x1024`, `1792x1792`, `1024x1792` or any combination of them.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageImagesRequestGroupByItem, typing.Sequence[UsageImagesRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `size`, `source` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/images",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "sources": sources,
                "sizes": sizes,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def moderations(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageModerationsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageModerationsRequestGroupByItem, typing.Sequence[UsageModerationsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageModerationsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageModerationsRequestGroupByItem, typing.Sequence[UsageModerationsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/moderations",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    def vector_stores(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageVectorStoresRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageVectorStoresRequestGroupByItem, typing.Sequence[UsageVectorStoresRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageVectorStoresRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        group_by : typing.Optional[typing.Union[UsageVectorStoresRequestGroupByItem, typing.Sequence[UsageVectorStoresRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/usage/vector_stores",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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


class AsyncRawUsageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def costs(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCostsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageCostsRequestGroupByItem, typing.Sequence[UsageCostsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCostsRequestBucketWidth]
            Width of each time bucket in response. Currently only `1d` is supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only costs for these projects.

        group_by : typing.Optional[typing.Union[UsageCostsRequestGroupByItem, typing.Sequence[UsageCostsRequestGroupByItem]]]
            Group the costs by the specified fields. Support fields include `project_id`, `line_item` and any combination of them.

        limit : typing.Optional[int]
            A limit on the number of buckets to be returned. Limit can range between 1 and 180, and the default is 7.

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Costs data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/costs",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def audio_speeches(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageAudioSpeechesRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageAudioSpeechesRequestGroupByItem, typing.Sequence[UsageAudioSpeechesRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageAudioSpeechesRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageAudioSpeechesRequestGroupByItem, typing.Sequence[UsageAudioSpeechesRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/audio_speeches",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def audio_transcriptions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageAudioTranscriptionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[
                UsageAudioTranscriptionsRequestGroupByItem, typing.Sequence[UsageAudioTranscriptionsRequestGroupByItem]
            ]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageAudioTranscriptionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageAudioTranscriptionsRequestGroupByItem, typing.Sequence[UsageAudioTranscriptionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/audio_transcriptions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def code_interpreter_sessions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCodeInterpreterSessionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[
                UsageCodeInterpreterSessionsRequestGroupByItem,
                typing.Sequence[UsageCodeInterpreterSessionsRequestGroupByItem],
            ]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCodeInterpreterSessionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        group_by : typing.Optional[typing.Union[UsageCodeInterpreterSessionsRequestGroupByItem, typing.Sequence[UsageCodeInterpreterSessionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/code_interpreter_sessions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def completions(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageCompletionsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        batch: typing.Optional[bool] = None,
        group_by: typing.Optional[
            typing.Union[UsageCompletionsRequestGroupByItem, typing.Sequence[UsageCompletionsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageCompletionsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        batch : typing.Optional[bool]
            If `true`, return batch jobs only. If `false`, return non-batch jobs only. By default, return both.

        group_by : typing.Optional[typing.Union[UsageCompletionsRequestGroupByItem, typing.Sequence[UsageCompletionsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `batch` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/completions",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "batch": batch,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def embeddings(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageEmbeddingsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageEmbeddingsRequestGroupByItem, typing.Sequence[UsageEmbeddingsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageEmbeddingsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageEmbeddingsRequestGroupByItem, typing.Sequence[UsageEmbeddingsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/embeddings",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def images(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageImagesRequestBucketWidth] = None,
        sources: typing.Optional[
            typing.Union[UsageImagesRequestSourcesItem, typing.Sequence[UsageImagesRequestSourcesItem]]
        ] = None,
        sizes: typing.Optional[
            typing.Union[UsageImagesRequestSizesItem, typing.Sequence[UsageImagesRequestSizesItem]]
        ] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageImagesRequestGroupByItem, typing.Sequence[UsageImagesRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageImagesRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        sources : typing.Optional[typing.Union[UsageImagesRequestSourcesItem, typing.Sequence[UsageImagesRequestSourcesItem]]]
            Return only usages for these sources. Possible values are `image.generation`, `image.edit`, `image.variation` or any combination of them.

        sizes : typing.Optional[typing.Union[UsageImagesRequestSizesItem, typing.Sequence[UsageImagesRequestSizesItem]]]
            Return only usages for these image sizes. Possible values are `256x256`, `512x512`, `1024x1024`, `1792x1792`, `1024x1792` or any combination of them.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageImagesRequestGroupByItem, typing.Sequence[UsageImagesRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `size`, `source` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/images",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "sources": sources,
                "sizes": sizes,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def moderations(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageModerationsRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        api_key_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        models: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageModerationsRequestGroupByItem, typing.Sequence[UsageModerationsRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageModerationsRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these users.

        api_key_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these API keys.

        models : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these models.

        group_by : typing.Optional[typing.Union[UsageModerationsRequestGroupByItem, typing.Sequence[UsageModerationsRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/moderations",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "user_ids": user_ids,
                "api_key_ids": api_key_ids,
                "models": models,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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

    async def vector_stores(
        self,
        *,
        start_time: int,
        end_time: typing.Optional[int] = None,
        bucket_width: typing.Optional[UsageVectorStoresRequestBucketWidth] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        group_by: typing.Optional[
            typing.Union[UsageVectorStoresRequestGroupByItem, typing.Sequence[UsageVectorStoresRequestGroupByItem]]
        ] = None,
        limit: typing.Optional[int] = None,
        page: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageResponse]:
        """
        Parameters
        ----------
        start_time : int
            Start time (Unix seconds) of the query time range, inclusive.

        end_time : typing.Optional[int]
            End time (Unix seconds) of the query time range, exclusive.

        bucket_width : typing.Optional[UsageVectorStoresRequestBucketWidth]
            Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only usage for these projects.

        group_by : typing.Optional[typing.Union[UsageVectorStoresRequestGroupByItem, typing.Sequence[UsageVectorStoresRequestGroupByItem]]]
            Group the usage data by the specified fields. Support fields include `project_id`.

        limit : typing.Optional[int]
            Specifies the number of buckets to return.
            - `bucket_width=1d`: default: 7, max: 31
            - `bucket_width=1h`: default: 24, max: 168
            - `bucket_width=1m`: default: 60, max: 1440

        page : typing.Optional[str]
            A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageResponse]
            Usage data retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/usage/vector_stores",
            method="GET",
            params={
                "start_time": start_time,
                "end_time": end_time,
                "bucket_width": bucket_width,
                "project_ids": project_ids,
                "group_by": group_by,
                "limit": limit,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageResponse,
                    parse_obj_as(
                        type_=UsageResponse,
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
