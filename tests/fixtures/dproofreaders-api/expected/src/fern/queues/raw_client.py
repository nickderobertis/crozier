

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
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.release_queue_detail import ReleaseQueueDetail
from .types.get_queues_queueid_projects_response_item import GetQueuesQueueidProjectsResponseItem
from .types.get_queues_queueid_stats_response_item import GetQueuesQueueidStatsResponseItem
from .types.get_queues_request_show import GetQueuesRequestShow
from pydantic import ValidationError


class RawQueuesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_queues(
        self,
        *,
        roundid: typing.Optional[str] = None,
        field: typing.Optional[str] = None,
        show: typing.Optional[GetQueuesRequestShow] = None,
        name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ReleaseQueueDetail]]:
        """
        Gets the release queues for a round (or all rounds)

        Parameters
        ----------
        roundid : typing.Optional[str]
            Round ID for queues (all rounds if not provided)

        field : typing.Optional[str]
            Queue field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        show : typing.Optional[GetQueuesRequestShow]
            Which queues to show. <dl> <dt>all</dt> <dd>all queues</dd> <dt>enabled</dt> <dd>queues that are enabled</dd> <dt>populated</dt> <dd>queues that are enabled and have projects to release</dd> </dl>

        name : typing.Optional[str]
            Release queue name substring to match. If not set, all queues are returned. <br><br> To request multiple possible queue names (results ORed together), append with [] and pass one per desired name (e.g. name[]=Klingon&name[]=Shakespeare).

        group : typing.Optional[str]
            Release queue group name substring to match. If not set all groups are returned (as well as all matching queues in those groups). <br><br> To match multiple possible group names (results ORed together), append with [] and pass one per desired name (e.g. group[]=PM&group[]=Math).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ReleaseQueueDetail]]
            Requested release queue list
        """
        _response = self._client_wrapper.httpx_client.request(
            "queues",
            method="GET",
            params={
                "roundid": roundid,
                "field": field,
                "show": show,
                "name": name,
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReleaseQueueDetail],
                    parse_obj_as(
                        type_=typing.List[ReleaseQueueDetail],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_queues_queueid_stats(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetQueuesQueueidStatsResponseItem]]:
        """
        Get release queue stats

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetQueuesQueueidStatsResponseItem]]
            Release queue stats
        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetQueuesQueueidStatsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetQueuesQueueidStatsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_queues_queueid_projects(
        self,
        queueid: int,
        *,
        unheld_only: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GetQueuesQueueidProjectsResponseItem]]:
        """
        Get projects in release queue

        Parameters
        ----------
        queueid : int
            Queue ID

        unheld_only : typing.Optional[bool]

        field : typing.Optional[str]
            Project field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=title&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetQueuesQueueidProjectsResponseItem]]
            Release queue projects
        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}/projects",
            method="GET",
            params={
                "unheld_only": unheld_only,
                "field": field,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetQueuesQueueidProjectsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetQueuesQueueidProjectsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_queues_queueid(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReleaseQueueDetail]:
        """
        Get release queue information

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleaseQueueDetail]
            Release queue information
        """
        _response = self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseQueueDetail,
                    parse_obj_as(
                        type_=ReleaseQueueDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawQueuesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_queues(
        self,
        *,
        roundid: typing.Optional[str] = None,
        field: typing.Optional[str] = None,
        show: typing.Optional[GetQueuesRequestShow] = None,
        name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ReleaseQueueDetail]]:
        """
        Gets the release queues for a round (or all rounds)

        Parameters
        ----------
        roundid : typing.Optional[str]
            Round ID for queues (all rounds if not provided)

        field : typing.Optional[str]
            Queue field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        show : typing.Optional[GetQueuesRequestShow]
            Which queues to show. <dl> <dt>all</dt> <dd>all queues</dd> <dt>enabled</dt> <dd>queues that are enabled</dd> <dt>populated</dt> <dd>queues that are enabled and have projects to release</dd> </dl>

        name : typing.Optional[str]
            Release queue name substring to match. If not set, all queues are returned. <br><br> To request multiple possible queue names (results ORed together), append with [] and pass one per desired name (e.g. name[]=Klingon&name[]=Shakespeare).

        group : typing.Optional[str]
            Release queue group name substring to match. If not set all groups are returned (as well as all matching queues in those groups). <br><br> To match multiple possible group names (results ORed together), append with [] and pass one per desired name (e.g. group[]=PM&group[]=Math).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ReleaseQueueDetail]]
            Requested release queue list
        """
        _response = await self._client_wrapper.httpx_client.request(
            "queues",
            method="GET",
            params={
                "roundid": roundid,
                "field": field,
                "show": show,
                "name": name,
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReleaseQueueDetail],
                    parse_obj_as(
                        type_=typing.List[ReleaseQueueDetail],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_queues_queueid_stats(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetQueuesQueueidStatsResponseItem]]:
        """
        Get release queue stats

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetQueuesQueueidStatsResponseItem]]
            Release queue stats
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetQueuesQueueidStatsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetQueuesQueueidStatsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_queues_queueid_projects(
        self,
        queueid: int,
        *,
        unheld_only: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GetQueuesQueueidProjectsResponseItem]]:
        """
        Get projects in release queue

        Parameters
        ----------
        queueid : int
            Queue ID

        unheld_only : typing.Optional[bool]

        field : typing.Optional[str]
            Project field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=title&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetQueuesQueueidProjectsResponseItem]]
            Release queue projects
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}/projects",
            method="GET",
            params={
                "unheld_only": unheld_only,
                "field": field,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetQueuesQueueidProjectsResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetQueuesQueueidProjectsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_queues_queueid(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReleaseQueueDetail]:
        """
        Get release queue information

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleaseQueueDetail]
            Release queue information
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"queues/{encode_path_param(queueid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseQueueDetail,
                    parse_obj_as(
                        type_=ReleaseQueueDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
