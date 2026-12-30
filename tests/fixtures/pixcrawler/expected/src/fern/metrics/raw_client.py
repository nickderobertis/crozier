

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.internal_server_error import InternalServerError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.metrics_summary import MetricsSummary
from ..types.processing_metric_response import ProcessingMetricResponse
from ..types.queue_metric_response import QueueMetricResponse
from ..types.resource_metric_response import ResourceMetricResponse
from pydantic import ValidationError


class RawMetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_processing_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        operation_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ProcessingMetricResponse]]:
        """
        Retrieve processing metrics with optional filters for job, user, time range, and operation type

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        user_id : typing.Optional[str]
            Filter by user ID

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        operation_type : typing.Optional[str]
            Filter by operation type

        status : typing.Optional[str]
            Filter by status

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ProcessingMetricResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/metrics/processing",
            method="GET",
            params={
                "job_id": job_id,
                "user_id": user_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "operation_type": operation_type,
                "status": status,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ProcessingMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ProcessingMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        metric_type: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        hostname: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourceMetricResponse]]:
        """
        Retrieve system resource usage metrics including CPU, memory, disk, and network

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        metric_type : typing.Optional[str]
            Filter by metric type

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        hostname : typing.Optional[str]
            Filter by hostname

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourceMetricResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/metrics/resources",
            method="GET",
            params={
                "job_id": job_id,
                "metric_type": metric_type,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "hostname": hostname,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourceMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ResourceMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def collect_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        hostname: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourceMetricResponse]]:
        """
        Trigger collection of current system resource metrics

        Parameters
        ----------
        job_id : typing.Optional[int]
            Associate metrics with job ID

        hostname : typing.Optional[str]
            Hostname for metrics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourceMetricResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/metrics/resources/collect",
            method="POST",
            params={
                "job_id": job_id,
                "hostname": hostname,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourceMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ResourceMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_queue_metrics(
        self,
        *,
        queue_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[QueueMetricResponse]]:
        """
        Retrieve task queue depth and status metrics

        Parameters
        ----------
        queue_name : typing.Optional[str]
            Filter by queue name

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[QueueMetricResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/metrics/queue",
            method="GET",
            params={
                "queue_name": queue_name,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueMetricResponse],
                    parse_obj_as(
                        type_=typing.List[QueueMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_latest_queue_status(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[QueueMetricResponse]:
        """
        Retrieve the most recent status for a specific queue

        Parameters
        ----------
        queue_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueueMetricResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/metrics/queue/{encode_path_param(queue_name)}/latest",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueueMetricResponse,
                    parse_obj_as(
                        type_=QueueMetricResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_metrics_summary(
        self,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MetricsSummary]:
        """
        Retrieve comprehensive metrics summary with aggregated statistics

        Parameters
        ----------
        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601). Defaults to 24 hours ago

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601). Defaults to now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MetricsSummary]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/metrics/summary",
            method="GET",
            params={
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsSummary,
                    parse_obj_as(
                        type_=MetricsSummary,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_processing_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        operation_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ProcessingMetricResponse]]:
        """
        Retrieve processing metrics with optional filters for job, user, time range, and operation type

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        user_id : typing.Optional[str]
            Filter by user ID

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        operation_type : typing.Optional[str]
            Filter by operation type

        status : typing.Optional[str]
            Filter by status

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ProcessingMetricResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/metrics/processing",
            method="GET",
            params={
                "job_id": job_id,
                "user_id": user_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "operation_type": operation_type,
                "status": status,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ProcessingMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ProcessingMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        metric_type: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        hostname: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourceMetricResponse]]:
        """
        Retrieve system resource usage metrics including CPU, memory, disk, and network

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        metric_type : typing.Optional[str]
            Filter by metric type

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        hostname : typing.Optional[str]
            Filter by hostname

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourceMetricResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/metrics/resources",
            method="GET",
            params={
                "job_id": job_id,
                "metric_type": metric_type,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "hostname": hostname,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourceMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ResourceMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def collect_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        hostname: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourceMetricResponse]]:
        """
        Trigger collection of current system resource metrics

        Parameters
        ----------
        job_id : typing.Optional[int]
            Associate metrics with job ID

        hostname : typing.Optional[str]
            Hostname for metrics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourceMetricResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/metrics/resources/collect",
            method="POST",
            params={
                "job_id": job_id,
                "hostname": hostname,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourceMetricResponse],
                    parse_obj_as(
                        type_=typing.List[ResourceMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_queue_metrics(
        self,
        *,
        queue_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[QueueMetricResponse]]:
        """
        Retrieve task queue depth and status metrics

        Parameters
        ----------
        queue_name : typing.Optional[str]
            Filter by queue name

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[QueueMetricResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/metrics/queue",
            method="GET",
            params={
                "queue_name": queue_name,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QueueMetricResponse],
                    parse_obj_as(
                        type_=typing.List[QueueMetricResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_latest_queue_status(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[QueueMetricResponse]:
        """
        Retrieve the most recent status for a specific queue

        Parameters
        ----------
        queue_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueueMetricResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/metrics/queue/{encode_path_param(queue_name)}/latest",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueueMetricResponse,
                    parse_obj_as(
                        type_=QueueMetricResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_metrics_summary(
        self,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MetricsSummary]:
        """
        Retrieve comprehensive metrics summary with aggregated statistics

        Parameters
        ----------
        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601). Defaults to 24 hours ago

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601). Defaults to now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MetricsSummary]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/metrics/summary",
            method="GET",
            params={
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsSummary,
                    parse_obj_as(
                        type_=MetricsSummary,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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
