

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.book_source import BookSource
from ..types.book_source_list_response import BookSourceListResponse
from ..types.book_source_order import BookSourceOrder
from ..types.book_source_rule_review import BookSourceRuleReview
from ..types.book_source_summary import BookSourceSummary
from ..types.error import Error
from ..types.import_book_sources_result import ImportBookSourcesResult
from ..types.import_options import ImportOptions
from ..types.rule_object import RuleObject
from .types.import_book_sources_request_payload import ImportBookSourcesRequestPayload
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBookSourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_book_sources(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        enabled_explore: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BookSourceListResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        keyword : typing.Optional[str]
            Matches source name, group, URL, or comment.

        group : typing.Optional[str]

        enabled : typing.Optional[bool]

        enabled_explore : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSourceListResponse]
            Book source page.
        """
        _response = self._client_wrapper.httpx_client.request(
            "book-sources",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "keyword": keyword,
                "group": group,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSourceListResponse,
                    parse_obj_as(
                        type_=BookSourceListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def create_book_source(
        self,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BookSource]:
        """
        Parameters
        ----------
        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSource]
            Created book source.
        """
        _response = self._client_wrapper.httpx_client.request(
            "book-sources",
            method="POST",
            json={
                "bookUrlPattern": book_url_pattern,
                "jsLib": js_lib,
                "enabledCookieJar": enabled_cookie_jar,
                "eventListener": event_listener,
                "customButton": custom_button,
                "concurrentRate": concurrent_rate,
                "header": header,
                "loginUrl": login_url,
                "loginUi": login_ui,
                "loginCheckJs": login_check_js,
                "coverDecodeJs": cover_decode_js,
                "bookSourceComment": book_source_comment,
                "variableComment": variable_comment,
                "lastUpdateTime": last_update_time,
                "exploreUrl": explore_url,
                "exploreScreen": explore_screen,
                "ruleExplore": rule_explore,
                "searchUrl": search_url,
                "ruleSearch": rule_search,
                "ruleBookInfo": rule_book_info,
                "ruleToc": rule_toc,
                "ruleContent": rule_content,
                "ruleReview": convert_and_respect_annotation_metadata(
                    object_=rule_review, annotation=typing.Optional[BookSourceRuleReview], direction="write"
                ),
                "sourceId": source_id,
                "bookSourceUrl": book_source_url,
                "bookSourceName": book_source_name,
                "bookSourceGroup": book_source_group,
                "bookSourceType": book_source_type,
                "customOrder": custom_order,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
                "respondTime": respond_time,
                "weight": weight,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def import_book_sources(
        self,
        *,
        payload: typing.Optional[ImportBookSourcesRequestPayload] = OMIT,
        remote_url: typing.Optional[str] = OMIT,
        options: typing.Optional[ImportOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ImportBookSourcesResult]:
        """
        Parameters
        ----------
        payload : typing.Optional[ImportBookSourcesRequestPayload]
            Single BookSource object, BookSource array, or sourceUrls aggregate document.

        remote_url : typing.Optional[str]
            Remote http/https URL that returns a Legado book source array. May end with

        options : typing.Optional[ImportOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImportBookSourcesResult]
            Import completed with itemized result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "book-sources/import",
            method="POST",
            json={
                "payload": convert_and_respect_annotation_metadata(
                    object_=payload, annotation=ImportBookSourcesRequestPayload, direction="write"
                ),
                "remoteUrl": remote_url,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=ImportOptions, direction="write"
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
                    ImportBookSourcesResult,
                    parse_obj_as(
                        type_=ImportBookSourcesResult,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BookSource]:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSource]
            Book source.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update_book_source(
        self,
        source_id_: str,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BookSource]:
        """
        Parameters
        ----------
        source_id_ : str

        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSource]
            Updated book source.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id_)}",
            method="PUT",
            json={
                "bookUrlPattern": book_url_pattern,
                "jsLib": js_lib,
                "enabledCookieJar": enabled_cookie_jar,
                "eventListener": event_listener,
                "customButton": custom_button,
                "concurrentRate": concurrent_rate,
                "header": header,
                "loginUrl": login_url,
                "loginUi": login_ui,
                "loginCheckJs": login_check_js,
                "coverDecodeJs": cover_decode_js,
                "bookSourceComment": book_source_comment,
                "variableComment": variable_comment,
                "lastUpdateTime": last_update_time,
                "exploreUrl": explore_url,
                "exploreScreen": explore_screen,
                "ruleExplore": rule_explore,
                "searchUrl": search_url,
                "ruleSearch": rule_search,
                "ruleBookInfo": rule_book_info,
                "ruleToc": rule_toc,
                "ruleContent": rule_content,
                "ruleReview": convert_and_respect_annotation_metadata(
                    object_=rule_review, annotation=typing.Optional[BookSourceRuleReview], direction="write"
                ),
                "sourceId": source_id,
                "bookSourceUrl": book_source_url,
                "bookSourceName": book_source_name,
                "bookSourceGroup": book_source_group,
                "bookSourceType": book_source_type,
                "customOrder": custom_order,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
                "respondTime": respond_time,
                "weight": weight,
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
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def delete_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update_book_source_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BookSourceSummary]:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSourceSummary]
            Updated source summary.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}/enabled",
            method="PATCH",
            json={
                "enabled": enabled,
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
                    BookSourceSummary,
                    parse_obj_as(
                        type_=BookSourceSummary,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update_book_source_explore_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BookSourceSummary]:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSourceSummary]
            Updated source summary.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}/explore-enabled",
            method="PATCH",
            json={
                "enabled": enabled,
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
                    BookSourceSummary,
                    parse_obj_as(
                        type_=BookSourceSummary,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def reorder_book_sources(
        self, *, orders: typing.Sequence[BookSourceOrder], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BookSourceListResponse]:
        """
        Parameters
        ----------
        orders : typing.Sequence[BookSourceOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BookSourceListResponse]
            Reordered sources.
        """
        _response = self._client_wrapper.httpx_client.request(
            "book-sources/reorder",
            method="PATCH",
            json={
                "orders": convert_and_respect_annotation_metadata(
                    object_=orders, annotation=typing.Sequence[BookSourceOrder], direction="write"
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
                    BookSourceListResponse,
                    parse_obj_as(
                        type_=BookSourceListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawBookSourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_book_sources(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        enabled_explore: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BookSourceListResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        keyword : typing.Optional[str]
            Matches source name, group, URL, or comment.

        group : typing.Optional[str]

        enabled : typing.Optional[bool]

        enabled_explore : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSourceListResponse]
            Book source page.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "book-sources",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "keyword": keyword,
                "group": group,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSourceListResponse,
                    parse_obj_as(
                        type_=BookSourceListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def create_book_source(
        self,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BookSource]:
        """
        Parameters
        ----------
        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSource]
            Created book source.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "book-sources",
            method="POST",
            json={
                "bookUrlPattern": book_url_pattern,
                "jsLib": js_lib,
                "enabledCookieJar": enabled_cookie_jar,
                "eventListener": event_listener,
                "customButton": custom_button,
                "concurrentRate": concurrent_rate,
                "header": header,
                "loginUrl": login_url,
                "loginUi": login_ui,
                "loginCheckJs": login_check_js,
                "coverDecodeJs": cover_decode_js,
                "bookSourceComment": book_source_comment,
                "variableComment": variable_comment,
                "lastUpdateTime": last_update_time,
                "exploreUrl": explore_url,
                "exploreScreen": explore_screen,
                "ruleExplore": rule_explore,
                "searchUrl": search_url,
                "ruleSearch": rule_search,
                "ruleBookInfo": rule_book_info,
                "ruleToc": rule_toc,
                "ruleContent": rule_content,
                "ruleReview": convert_and_respect_annotation_metadata(
                    object_=rule_review, annotation=typing.Optional[BookSourceRuleReview], direction="write"
                ),
                "sourceId": source_id,
                "bookSourceUrl": book_source_url,
                "bookSourceName": book_source_name,
                "bookSourceGroup": book_source_group,
                "bookSourceType": book_source_type,
                "customOrder": custom_order,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
                "respondTime": respond_time,
                "weight": weight,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def import_book_sources(
        self,
        *,
        payload: typing.Optional[ImportBookSourcesRequestPayload] = OMIT,
        remote_url: typing.Optional[str] = OMIT,
        options: typing.Optional[ImportOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ImportBookSourcesResult]:
        """
        Parameters
        ----------
        payload : typing.Optional[ImportBookSourcesRequestPayload]
            Single BookSource object, BookSource array, or sourceUrls aggregate document.

        remote_url : typing.Optional[str]
            Remote http/https URL that returns a Legado book source array. May end with

        options : typing.Optional[ImportOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImportBookSourcesResult]
            Import completed with itemized result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "book-sources/import",
            method="POST",
            json={
                "payload": convert_and_respect_annotation_metadata(
                    object_=payload, annotation=ImportBookSourcesRequestPayload, direction="write"
                ),
                "remoteUrl": remote_url,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=ImportOptions, direction="write"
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
                    ImportBookSourcesResult,
                    parse_obj_as(
                        type_=ImportBookSourcesResult,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BookSource]:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSource]
            Book source.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update_book_source(
        self,
        source_id_: str,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BookSource]:
        """
        Parameters
        ----------
        source_id_ : str

        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSource]
            Updated book source.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id_)}",
            method="PUT",
            json={
                "bookUrlPattern": book_url_pattern,
                "jsLib": js_lib,
                "enabledCookieJar": enabled_cookie_jar,
                "eventListener": event_listener,
                "customButton": custom_button,
                "concurrentRate": concurrent_rate,
                "header": header,
                "loginUrl": login_url,
                "loginUi": login_ui,
                "loginCheckJs": login_check_js,
                "coverDecodeJs": cover_decode_js,
                "bookSourceComment": book_source_comment,
                "variableComment": variable_comment,
                "lastUpdateTime": last_update_time,
                "exploreUrl": explore_url,
                "exploreScreen": explore_screen,
                "ruleExplore": rule_explore,
                "searchUrl": search_url,
                "ruleSearch": rule_search,
                "ruleBookInfo": rule_book_info,
                "ruleToc": rule_toc,
                "ruleContent": rule_content,
                "ruleReview": convert_and_respect_annotation_metadata(
                    object_=rule_review, annotation=typing.Optional[BookSourceRuleReview], direction="write"
                ),
                "sourceId": source_id,
                "bookSourceUrl": book_source_url,
                "bookSourceName": book_source_name,
                "bookSourceGroup": book_source_group,
                "bookSourceType": book_source_type,
                "customOrder": custom_order,
                "enabled": enabled,
                "enabledExplore": enabled_explore,
                "respondTime": respond_time,
                "weight": weight,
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
                    BookSource,
                    parse_obj_as(
                        type_=BookSource,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def delete_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update_book_source_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BookSourceSummary]:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSourceSummary]
            Updated source summary.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}/enabled",
            method="PATCH",
            json={
                "enabled": enabled,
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
                    BookSourceSummary,
                    parse_obj_as(
                        type_=BookSourceSummary,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update_book_source_explore_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BookSourceSummary]:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSourceSummary]
            Updated source summary.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"book-sources/{encode_path_param(source_id)}/explore-enabled",
            method="PATCH",
            json={
                "enabled": enabled,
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
                    BookSourceSummary,
                    parse_obj_as(
                        type_=BookSourceSummary,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def reorder_book_sources(
        self, *, orders: typing.Sequence[BookSourceOrder], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BookSourceListResponse]:
        """
        Parameters
        ----------
        orders : typing.Sequence[BookSourceOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BookSourceListResponse]
            Reordered sources.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "book-sources/reorder",
            method="PATCH",
            json={
                "orders": convert_and_respect_annotation_metadata(
                    object_=orders, annotation=typing.Sequence[BookSourceOrder], direction="write"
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
                    BookSourceListResponse,
                    parse_obj_as(
                        type_=BookSourceListResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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
