

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.impressions_usage import ImpressionsUsage
from ..types.impressions_usage_summary import ImpressionsUsageSummary
from .types.get_impressions_usage_request_request_platforms_item import GetImpressionsUsageRequestRequestPlatformsItem
from pydantic import ValidationError


class RawImpressionsUsageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_impressions_usage_request(
        self,
        account_id: int,
        *,
        usage_date_from: str,
        usage_date_to: str,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        platforms: typing.Optional[
            typing.Union[
                GetImpressionsUsageRequestRequestPlatformsItem,
                typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem],
            ]
        ] = None,
        query: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ImpressionsUsage]]:
        """
        (BETA) Get Impressions Usage by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        usage_date_from : str
            Start date of date range

        usage_date_to : str
            End date of date range

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        platforms : typing.Optional[typing.Union[GetImpressionsUsageRequestRequestPlatformsItem, typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem]]]
            The platform of the Project

        query : typing.Optional[str]
            Search by experiment_id, project_id.

        sort : typing.Optional[str]
            The property to sort by.

        order : typing.Optional[str]
            The property to sort by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ImpressionsUsage]]
            Return Impression Usage info for account
        """
        _response = self._client_wrapper.httpx_client.request(
            f"billing/usage/{encode_path_param(account_id)}",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "usage_date_from": usage_date_from,
                "usage_date_to": usage_date_to,
                "platforms": platforms,
                "query": query,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ImpressionsUsage],
                    parse_obj_as(
                        type_=typing.List[ImpressionsUsage],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def get_impressions_usage_summary_request(
        self, account_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ImpressionsUsageSummary]:
        """
        (BETA) Get Impressions Usage Summary by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImpressionsUsageSummary]
            Return Impression Usage Summary for account
        """
        _response = self._client_wrapper.httpx_client.request(
            f"billing/usage/{encode_path_param(account_id)}/summary",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImpressionsUsageSummary,
                    parse_obj_as(
                        type_=ImpressionsUsageSummary,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawImpressionsUsageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_impressions_usage_request(
        self,
        account_id: int,
        *,
        usage_date_from: str,
        usage_date_to: str,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        platforms: typing.Optional[
            typing.Union[
                GetImpressionsUsageRequestRequestPlatformsItem,
                typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem],
            ]
        ] = None,
        query: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ImpressionsUsage]]:
        """
        (BETA) Get Impressions Usage by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        usage_date_from : str
            Start date of date range

        usage_date_to : str
            End date of date range

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        platforms : typing.Optional[typing.Union[GetImpressionsUsageRequestRequestPlatformsItem, typing.Sequence[GetImpressionsUsageRequestRequestPlatformsItem]]]
            The platform of the Project

        query : typing.Optional[str]
            Search by experiment_id, project_id.

        sort : typing.Optional[str]
            The property to sort by.

        order : typing.Optional[str]
            The property to sort by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ImpressionsUsage]]
            Return Impression Usage info for account
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"billing/usage/{encode_path_param(account_id)}",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "usage_date_from": usage_date_from,
                "usage_date_to": usage_date_to,
                "platforms": platforms,
                "query": query,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ImpressionsUsage],
                    parse_obj_as(
                        type_=typing.List[ImpressionsUsage],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def get_impressions_usage_summary_request(
        self, account_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ImpressionsUsageSummary]:
        """
        (BETA) Get Impressions Usage Summary by account id

        Parameters
        ----------
        account_id : int
            The account ID of the customer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImpressionsUsageSummary]
            Return Impression Usage Summary for account
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"billing/usage/{encode_path_param(account_id)}/summary",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImpressionsUsageSummary,
                    parse_obj_as(
                        type_=ImpressionsUsageSummary,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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
