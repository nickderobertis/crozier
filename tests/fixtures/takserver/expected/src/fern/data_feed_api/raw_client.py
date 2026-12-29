

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.api_response_data_feed_stats import ApiResponseDataFeedStats
from ..types.api_response_list_data_feed import ApiResponseListDataFeed
from ..types.api_response_list_data_feed_stats import ApiResponseListDataFeedStats
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_predicate_data_feed import ApiResponsePredicateDataFeed
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDataFeedApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_predicate_data_feed(
        self,
        *,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/predicate",
            method="POST",
            json={
                "uuid": uuid_,
                "name": name,
                "predicateLang": predicate_lang,
                "dataSourceEndpoint": data_source_endpoint,
                "predicate": predicate,
                "authType": auth_type,
                "tags": tags,
                "archive": archive,
                "sync": sync,
                "filterGroups": filter_groups,
                "federated": federated,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    def update_predicate_data_feed(
        self,
        *,
        update_groups: typing.Optional[bool] = None,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        update_groups : typing.Optional[bool]

        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/predicate",
            method="PUT",
            params={
                "updateGroups": update_groups,
            },
            json={
                "uuid": uuid_,
                "name": name,
                "predicateLang": predicate_lang,
                "dataSourceEndpoint": data_source_endpoint,
                "predicate": predicate,
                "authType": auth_type,
                "tags": tags,
                "archive": archive,
                "sync": sync,
                "filterGroups": filter_groups,
                "federated": federated,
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
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    def get_data_feeds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListDataFeed]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListDataFeed,
                    parse_obj_as(
                        type_=ApiResponseListDataFeed,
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

    def get_existing_cot_types_for_data_feed(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(uuid_)}/cots_types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def get_cots_for_data_feed_by_cot_type(
        self, uuid_: str, cot_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        uuid_ : str

        cot_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(uuid_)}/cots/{encode_path_param(cot_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def get_stats_for_data_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListDataFeedStats]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListDataFeedStats]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListDataFeedStats,
                    parse_obj_as(
                        type_=ApiResponseListDataFeedStats,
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

    def get_stats_for_data_feed1(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseDataFeedStats]:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseDataFeedStats]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/stats/{encode_path_param(uuid_)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeedStats,
                    parse_obj_as(
                        type_=ApiResponseDataFeedStats,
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

    def get_predicate_data_feed_by_guid(
        self, feed_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        feed_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/predicate/{encode_path_param(feed_uuid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    def get_data_feeds_in_bbox(
        self, bbox: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        bbox : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/bounds/{encode_path_param(bbox)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def get_data_feeds_in_polygon(
        self,
        *,
        points: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        points : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/bounds/polygon",
            method="GET",
            params={
                "points": points,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def delete_predicate_data_feed(
        self, feed_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        feed_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/predicate/{encode_path_param(feed_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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


class AsyncRawDataFeedApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_predicate_data_feed(
        self,
        *,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/predicate",
            method="POST",
            json={
                "uuid": uuid_,
                "name": name,
                "predicateLang": predicate_lang,
                "dataSourceEndpoint": data_source_endpoint,
                "predicate": predicate,
                "authType": auth_type,
                "tags": tags,
                "archive": archive,
                "sync": sync,
                "filterGroups": filter_groups,
                "federated": federated,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    async def update_predicate_data_feed(
        self,
        *,
        update_groups: typing.Optional[bool] = None,
        uuid_: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        predicate_lang: typing.Optional[str] = OMIT,
        data_source_endpoint: typing.Optional[str] = OMIT,
        predicate: typing.Optional[str] = OMIT,
        auth_type: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        filter_groups: typing.Optional[typing.Sequence[str]] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        update_groups : typing.Optional[bool]

        uuid_ : typing.Optional[str]

        name : typing.Optional[str]

        predicate_lang : typing.Optional[str]

        data_source_endpoint : typing.Optional[str]

        predicate : typing.Optional[str]

        auth_type : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        archive : typing.Optional[bool]

        sync : typing.Optional[bool]

        filter_groups : typing.Optional[typing.Sequence[str]]

        federated : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/predicate",
            method="PUT",
            params={
                "updateGroups": update_groups,
            },
            json={
                "uuid": uuid_,
                "name": name,
                "predicateLang": predicate_lang,
                "dataSourceEndpoint": data_source_endpoint,
                "predicate": predicate,
                "authType": auth_type,
                "tags": tags,
                "archive": archive,
                "sync": sync,
                "filterGroups": filter_groups,
                "federated": federated,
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
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    async def get_data_feeds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListDataFeed]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListDataFeed,
                    parse_obj_as(
                        type_=ApiResponseListDataFeed,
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

    async def get_existing_cot_types_for_data_feed(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(uuid_)}/cots_types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def get_cots_for_data_feed_by_cot_type(
        self, uuid_: str, cot_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        uuid_ : str

        cot_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/{encode_path_param(uuid_)}/cots/{encode_path_param(cot_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def get_stats_for_data_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListDataFeedStats]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListDataFeedStats]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListDataFeedStats,
                    parse_obj_as(
                        type_=ApiResponseListDataFeedStats,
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

    async def get_stats_for_data_feed1(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseDataFeedStats]:
        """
        Parameters
        ----------
        uuid_ : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseDataFeedStats]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/stats/{encode_path_param(uuid_)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseDataFeedStats,
                    parse_obj_as(
                        type_=ApiResponseDataFeedStats,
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

    async def get_predicate_data_feed_by_guid(
        self, feed_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        feed_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/predicate/{encode_path_param(feed_uuid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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

    async def get_data_feeds_in_bbox(
        self, bbox: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        bbox : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/bounds/{encode_path_param(bbox)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def get_data_feeds_in_polygon(
        self,
        *,
        points: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        points : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/datafeeds/bounds/polygon",
            method="GET",
            params={
                "points": points,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def delete_predicate_data_feed(
        self, feed_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponsePredicateDataFeed]:
        """
        Parameters
        ----------
        feed_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponsePredicateDataFeed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/datafeeds/predicate/{encode_path_param(feed_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponsePredicateDataFeed,
                    parse_obj_as(
                        type_=ApiResponsePredicateDataFeed,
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
