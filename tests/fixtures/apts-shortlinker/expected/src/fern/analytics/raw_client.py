

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.api_response_device_analytics_response import ApiResponseDeviceAnalyticsResponse
from ..types.api_response_link_analytics import ApiResponseLinkAnalytics
from ..types.api_response_trend_data import ApiResponseTrendData
from ..types.api_response_vec_geo_stats import ApiResponseVecGeoStats
from ..types.api_response_vec_referrer_stats import ApiResponseVecReferrerStats
from ..types.api_response_vec_top_link import ApiResponseVecTopLink
from ..types.group_by import GroupBy
from pydantic import ValidationError


class RawAnalyticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_device_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseDeviceAnalyticsResponse]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDeviceAnalyticsResponse]
            Device statistics
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/devices",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDeviceAnalyticsResponse,
                    parse_obj_as(
                        type_=ApiResponseDeviceAnalyticsResponse,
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

    def export_analytics_report(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Analytics CSV report
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/export",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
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

    def get_geo_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseVecGeoStats]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseVecGeoStats]
            Geographic statistics
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/geo",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecGeoStats,
                    parse_obj_as(
                        type_=ApiResponseVecGeoStats,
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

    def get_referrer_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseVecReferrerStats]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseVecReferrerStats]
            Referrer statistics
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/referrers",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecReferrerStats,
                    parse_obj_as(
                        type_=ApiResponseVecReferrerStats,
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

    def get_top_links(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseVecTopLink]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseVecTopLink]
            Top links
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/top",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecTopLink,
                    parse_obj_as(
                        type_=ApiResponseVecTopLink,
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

    def get_analytics_trends(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseTrendData]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseTrendData]
            Click trend
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/trends",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseTrendData,
                    parse_obj_as(
                        type_=ApiResponseTrendData,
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

    def get_link_analytics(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseLinkAnalytics]:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseLinkAnalytics]
            Link analytics
        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/v1/links/{encode_path_param(code)}/analytics",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLinkAnalytics,
                    parse_obj_as(
                        type_=ApiResponseLinkAnalytics,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_link_device_stats(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseDeviceAnalyticsResponse]:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDeviceAnalyticsResponse]
            Link device statistics
        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/v1/links/{encode_path_param(code)}/analytics/devices",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDeviceAnalyticsResponse,
                    parse_obj_as(
                        type_=ApiResponseDeviceAnalyticsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAnalyticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_device_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseDeviceAnalyticsResponse]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDeviceAnalyticsResponse]
            Device statistics
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/devices",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDeviceAnalyticsResponse,
                    parse_obj_as(
                        type_=ApiResponseDeviceAnalyticsResponse,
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

    async def export_analytics_report(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Analytics CSV report
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/export",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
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

    async def get_geo_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseVecGeoStats]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseVecGeoStats]
            Geographic statistics
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/geo",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecGeoStats,
                    parse_obj_as(
                        type_=ApiResponseVecGeoStats,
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

    async def get_referrer_stats(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseVecReferrerStats]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseVecReferrerStats]
            Referrer statistics
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/referrers",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecReferrerStats,
                    parse_obj_as(
                        type_=ApiResponseVecReferrerStats,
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

    async def get_top_links(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseVecTopLink]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseVecTopLink]
            Top links
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/top",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseVecTopLink,
                    parse_obj_as(
                        type_=ApiResponseVecTopLink,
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

    async def get_analytics_trends(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseTrendData]:
        """
        Parameters
        ----------
        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseTrendData]
            Click trend
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/v1/analytics/trends",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseTrendData,
                    parse_obj_as(
                        type_=ApiResponseTrendData,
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

    async def get_link_analytics(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseLinkAnalytics]:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseLinkAnalytics]
            Link analytics
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/v1/links/{encode_path_param(code)}/analytics",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLinkAnalytics,
                    parse_obj_as(
                        type_=ApiResponseLinkAnalytics,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_link_device_stats(
        self,
        code: str,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        group_by: typing.Optional[GroupBy] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseDeviceAnalyticsResponse]:
        """
        Parameters
        ----------
        code : str
            Short code

        start_date : typing.Optional[str]
            开始日期 (ISO 8601)

        end_date : typing.Optional[str]
            结束日期 (ISO 8601)

        group_by : typing.Optional[GroupBy]
            分组方式

        limit : typing.Optional[int]
            返回数量限制

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDeviceAnalyticsResponse]
            Link device statistics
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/v1/links/{encode_path_param(code)}/analytics/devices",
            method="GET",
            params={
                "start_date": start_date,
                "end_date": end_date,
                "group_by": group_by,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDeviceAnalyticsResponse,
                    parse_obj_as(
                        type_=ApiResponseDeviceAnalyticsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
