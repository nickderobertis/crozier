

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.get_attempt_metrics_request_dimensions import GetAttemptMetricsRequestDimensions
from ..types.get_attempt_metrics_request_filters_destination_type import GetAttemptMetricsRequestFiltersDestinationType
from ..types.get_attempt_metrics_request_filters_status import GetAttemptMetricsRequestFiltersStatus
from ..types.get_event_metrics_request_dimensions import GetEventMetricsRequestDimensions
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.metrics_response import MetricsResponse
from ..types.unauthorized import Unauthorized
from .types.get_attempt_metrics_request_filters_manual import GetAttemptMetricsRequestFiltersManual
from .types.get_attempt_metrics_request_measures import GetAttemptMetricsRequestMeasures
from .types.get_attempt_metrics_request_time import GetAttemptMetricsRequestTime
from .types.get_event_metrics_request_measures import GetEventMetricsRequestMeasures
from .types.get_event_metrics_request_time import GetEventMetricsRequestTime
from pydantic import ValidationError


class RawMetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_event_metrics(
        self,
        *,
        time: GetEventMetricsRequestTime,
        measures: GetEventMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetEventMetricsRequestDimensions] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MetricsResponse]:
        """
        Returns aggregated event publish metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `rate`

        **Dimensions:** `tenant_id` (admin-only), `topic`, `destination_id`

        **Filters:** `tenant_id` (admin-only), `topic`, `destination_id`

        Parameters
        ----------
        time : GetEventMetricsRequestTime
            Time range for the metrics query.

        measures : GetEventMetricsRequestMeasures
            Measures to compute. At least one required. `rate` is events/second throughput. Use bracket notation for multiple values (e.g., `measures[0]=count`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetEventMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=topic&dimensions[1]=destination_id`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MetricsResponse]
            Aggregated event metrics.
        """
        _response = self._client_wrapper.httpx_client.request(
            "metrics/events",
            method="GET",
            params={
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=GetEventMetricsRequestTime, direction="write"
                ),
                "granularity": granularity,
                "measures": convert_and_respect_annotation_metadata(
                    object_=measures, annotation=GetEventMetricsRequestMeasures, direction="write"
                ),
                "dimensions": convert_and_respect_annotation_metadata(
                    object_=dimensions, annotation=GetEventMetricsRequestDimensions, direction="write"
                ),
                "filters[topic]": filters_topic,
                "filters[destination_id]": filters_destination_id,
                "filters[tenant_id]": filters_tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsResponse,
                    parse_obj_as(
                        type_=MetricsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_attempt_metrics(
        self,
        *,
        time: GetAttemptMetricsRequestTime,
        measures: GetAttemptMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetAttemptMetricsRequestDimensions] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_type: typing.Optional[GetAttemptMetricsRequestFiltersDestinationType] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_status: typing.Optional[GetAttemptMetricsRequestFiltersStatus] = None,
        filters_code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_manual: typing.Optional[GetAttemptMetricsRequestFiltersManual] = None,
        filters_attempt_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MetricsResponse]:
        """
        Returns aggregated delivery attempt metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `successful_count`, `failed_count`, `error_rate`,
        `first_attempt_count`, `retry_count`, `manual_retry_count`, `avg_attempt_number`,
        `rate`, `successful_rate`, `failed_rate`

        **Dimensions:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        **Filters:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        Parameters
        ----------
        time : GetAttemptMetricsRequestTime
            Time range for the metrics query.

        measures : GetAttemptMetricsRequestMeasures
            Measures to compute. At least one required. Rate measures (`rate`, `successful_rate`, `failed_rate`) are throughput in events/second. Use bracket notation for multiple values (e.g., `measures[0]=count&measures[1]=error_rate`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetAttemptMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=status&dimensions[1]=destination_id`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_destination_type : typing.Optional[GetAttemptMetricsRequestFiltersDestinationType]
            Filter by destination type(s). Use bracket notation for multiple values (e.g., `filters[destination_type][0]=webhook&filters[destination_type][1]=aws_sqs`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_status : typing.Optional[GetAttemptMetricsRequestFiltersStatus]
            Filter by attempt status(es). Use bracket notation for multiple values (e.g., `filters[status][0]=success&filters[status][1]=failed`).

        filters_code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP status code(s). Use bracket notation for multiple values (e.g., `filters[code][0]=200&filters[code][1]=500`).

        filters_manual : typing.Optional[GetAttemptMetricsRequestFiltersManual]
            Filter by manual retry flag.

        filters_attempt_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by attempt number(s). Use bracket notation for multiple values (e.g., `filters[attempt_number][0]=1&filters[attempt_number][1]=2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MetricsResponse]
            Aggregated attempt metrics.
        """
        _response = self._client_wrapper.httpx_client.request(
            "metrics/attempts",
            method="GET",
            params={
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=GetAttemptMetricsRequestTime, direction="write"
                ),
                "granularity": granularity,
                "measures": convert_and_respect_annotation_metadata(
                    object_=measures, annotation=GetAttemptMetricsRequestMeasures, direction="write"
                ),
                "dimensions": convert_and_respect_annotation_metadata(
                    object_=dimensions, annotation=GetAttemptMetricsRequestDimensions, direction="write"
                ),
                "filters[destination_id]": filters_destination_id,
                "filters[destination_type]": convert_and_respect_annotation_metadata(
                    object_=filters_destination_type,
                    annotation=GetAttemptMetricsRequestFiltersDestinationType,
                    direction="write",
                ),
                "filters[topic]": filters_topic,
                "filters[status]": convert_and_respect_annotation_metadata(
                    object_=filters_status, annotation=GetAttemptMetricsRequestFiltersStatus, direction="write"
                ),
                "filters[code]": filters_code,
                "filters[manual]": filters_manual,
                "filters[attempt_number]": filters_attempt_number,
                "filters[tenant_id]": filters_tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsResponse,
                    parse_obj_as(
                        type_=MetricsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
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

    async def get_event_metrics(
        self,
        *,
        time: GetEventMetricsRequestTime,
        measures: GetEventMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetEventMetricsRequestDimensions] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MetricsResponse]:
        """
        Returns aggregated event publish metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `rate`

        **Dimensions:** `tenant_id` (admin-only), `topic`, `destination_id`

        **Filters:** `tenant_id` (admin-only), `topic`, `destination_id`

        Parameters
        ----------
        time : GetEventMetricsRequestTime
            Time range for the metrics query.

        measures : GetEventMetricsRequestMeasures
            Measures to compute. At least one required. `rate` is events/second throughput. Use bracket notation for multiple values (e.g., `measures[0]=count`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetEventMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=topic&dimensions[1]=destination_id`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MetricsResponse]
            Aggregated event metrics.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "metrics/events",
            method="GET",
            params={
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=GetEventMetricsRequestTime, direction="write"
                ),
                "granularity": granularity,
                "measures": convert_and_respect_annotation_metadata(
                    object_=measures, annotation=GetEventMetricsRequestMeasures, direction="write"
                ),
                "dimensions": convert_and_respect_annotation_metadata(
                    object_=dimensions, annotation=GetEventMetricsRequestDimensions, direction="write"
                ),
                "filters[topic]": filters_topic,
                "filters[destination_id]": filters_destination_id,
                "filters[tenant_id]": filters_tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsResponse,
                    parse_obj_as(
                        type_=MetricsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_attempt_metrics(
        self,
        *,
        time: GetAttemptMetricsRequestTime,
        measures: GetAttemptMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetAttemptMetricsRequestDimensions] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_type: typing.Optional[GetAttemptMetricsRequestFiltersDestinationType] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_status: typing.Optional[GetAttemptMetricsRequestFiltersStatus] = None,
        filters_code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_manual: typing.Optional[GetAttemptMetricsRequestFiltersManual] = None,
        filters_attempt_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MetricsResponse]:
        """
        Returns aggregated delivery attempt metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `successful_count`, `failed_count`, `error_rate`,
        `first_attempt_count`, `retry_count`, `manual_retry_count`, `avg_attempt_number`,
        `rate`, `successful_rate`, `failed_rate`

        **Dimensions:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        **Filters:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        Parameters
        ----------
        time : GetAttemptMetricsRequestTime
            Time range for the metrics query.

        measures : GetAttemptMetricsRequestMeasures
            Measures to compute. At least one required. Rate measures (`rate`, `successful_rate`, `failed_rate`) are throughput in events/second. Use bracket notation for multiple values (e.g., `measures[0]=count&measures[1]=error_rate`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetAttemptMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=status&dimensions[1]=destination_id`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_destination_type : typing.Optional[GetAttemptMetricsRequestFiltersDestinationType]
            Filter by destination type(s). Use bracket notation for multiple values (e.g., `filters[destination_type][0]=webhook&filters[destination_type][1]=aws_sqs`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_status : typing.Optional[GetAttemptMetricsRequestFiltersStatus]
            Filter by attempt status(es). Use bracket notation for multiple values (e.g., `filters[status][0]=success&filters[status][1]=failed`).

        filters_code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP status code(s). Use bracket notation for multiple values (e.g., `filters[code][0]=200&filters[code][1]=500`).

        filters_manual : typing.Optional[GetAttemptMetricsRequestFiltersManual]
            Filter by manual retry flag.

        filters_attempt_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by attempt number(s). Use bracket notation for multiple values (e.g., `filters[attempt_number][0]=1&filters[attempt_number][1]=2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MetricsResponse]
            Aggregated attempt metrics.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "metrics/attempts",
            method="GET",
            params={
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=GetAttemptMetricsRequestTime, direction="write"
                ),
                "granularity": granularity,
                "measures": convert_and_respect_annotation_metadata(
                    object_=measures, annotation=GetAttemptMetricsRequestMeasures, direction="write"
                ),
                "dimensions": convert_and_respect_annotation_metadata(
                    object_=dimensions, annotation=GetAttemptMetricsRequestDimensions, direction="write"
                ),
                "filters[destination_id]": filters_destination_id,
                "filters[destination_type]": convert_and_respect_annotation_metadata(
                    object_=filters_destination_type,
                    annotation=GetAttemptMetricsRequestFiltersDestinationType,
                    direction="write",
                ),
                "filters[topic]": filters_topic,
                "filters[status]": convert_and_respect_annotation_metadata(
                    object_=filters_status, annotation=GetAttemptMetricsRequestFiltersStatus, direction="write"
                ),
                "filters[code]": filters_code,
                "filters[manual]": filters_manual,
                "filters[attempt_number]": filters_attempt_number,
                "filters[tenant_id]": filters_tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MetricsResponse,
                    parse_obj_as(
                        type_=MetricsResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
