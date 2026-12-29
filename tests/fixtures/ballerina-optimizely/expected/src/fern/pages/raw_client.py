

import datetime as dt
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
from ..errors.gone_error import GoneError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.page import Page
from ..types.page_activation_type import PageActivationType
from ..types.page_category import PageCategory
from ..types.page_page_type import PagePageType
from .types.page_update_activation_type import PageUpdateActivationType
from .types.page_update_category import PageUpdateCategory
from .types.page_update_page_type import PageUpdatePageType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_pages(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Page]]:
        """
        List all Pages for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Pages for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Page]]
            Return Project Pages info
        """
        _response = self._client_wrapper.httpx_client.request(
            "pages",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Page],
                    parse_obj_as(
                        type_=typing.List[Page],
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

    def create_page(
        self,
        *,
        edit_url: str,
        name: str,
        project_id: int,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        page_type: typing.Optional[PagePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Page]:
        """
        Create a new Page in a provided Project

        Parameters
        ----------
        edit_url : str
            URL of the Page

        name : str
            Name of the Page

        project_id : int
            ID of the Page's Project

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page has been archived

        category : typing.Optional[PageCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        created : typing.Optional[dt.datetime]
            Date created

        id : typing.Optional[int]
            The unique identifier of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        page_type : typing.Optional[PagePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Page]
            Return the created Page
        """
        _response = self._client_wrapper.httpx_client.request(
            "pages",
            method="POST",
            json={
                "activation_code": activation_code,
                "activation_type": activation_type,
                "archived": archived,
                "category": category,
                "conditions": conditions,
                "created": created,
                "edit_url": edit_url,
                "id": id,
                "key": key,
                "last_modified": last_modified,
                "name": name,
                "page_type": page_type,
                "project_id": project_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Page,
                    parse_obj_as(
                        type_=Page,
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

    def get_page(self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Page]:
        """
        Get metadata for a single Page.

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Page]
            Return Page info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Page,
                    parse_obj_as(
                        type_=Page,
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

    def delete_page(
        self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a Page within a Project by ID

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 410:
                raise GoneError(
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

    def update_page(
        self,
        page_id: int,
        *,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageUpdateActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageUpdateCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_type: typing.Optional[PageUpdatePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Page]:
        """
        Update a Page in a provided Project

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to change

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageUpdateActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page is archived

        category : typing.Optional[PageUpdateCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        edit_url : typing.Optional[str]
            URL of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        name : typing.Optional[str]
            Page Name

        page_type : typing.Optional[PageUpdatePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Page]
            Return the updated Page
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="PATCH",
            json={
                "activation_code": activation_code,
                "activation_type": activation_type,
                "archived": archived,
                "category": category,
                "conditions": conditions,
                "edit_url": edit_url,
                "key": key,
                "name": name,
                "page_type": page_type,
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
                    Page,
                    parse_obj_as(
                        type_=Page,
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


class AsyncRawPagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_pages(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Page]]:
        """
        List all Pages for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Pages for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Page]]
            Return Project Pages info
        """
        _response = await self._client_wrapper.httpx_client.request(
            "pages",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Page],
                    parse_obj_as(
                        type_=typing.List[Page],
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

    async def create_page(
        self,
        *,
        edit_url: str,
        name: str,
        project_id: int,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        page_type: typing.Optional[PagePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Page]:
        """
        Create a new Page in a provided Project

        Parameters
        ----------
        edit_url : str
            URL of the Page

        name : str
            Name of the Page

        project_id : int
            ID of the Page's Project

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page has been archived

        category : typing.Optional[PageCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        created : typing.Optional[dt.datetime]
            Date created

        id : typing.Optional[int]
            The unique identifier of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        page_type : typing.Optional[PagePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Page]
            Return the created Page
        """
        _response = await self._client_wrapper.httpx_client.request(
            "pages",
            method="POST",
            json={
                "activation_code": activation_code,
                "activation_type": activation_type,
                "archived": archived,
                "category": category,
                "conditions": conditions,
                "created": created,
                "edit_url": edit_url,
                "id": id,
                "key": key,
                "last_modified": last_modified,
                "name": name,
                "page_type": page_type,
                "project_id": project_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Page,
                    parse_obj_as(
                        type_=Page,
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

    async def get_page(
        self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Page]:
        """
        Get metadata for a single Page.

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Page]
            Return Page info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Page,
                    parse_obj_as(
                        type_=Page,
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

    async def delete_page(
        self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a Page within a Project by ID

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 410:
                raise GoneError(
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

    async def update_page(
        self,
        page_id: int,
        *,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageUpdateActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageUpdateCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_type: typing.Optional[PageUpdatePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Page]:
        """
        Update a Page in a provided Project

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to change

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageUpdateActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page is archived

        category : typing.Optional[PageUpdateCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        edit_url : typing.Optional[str]
            URL of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        name : typing.Optional[str]
            Page Name

        page_type : typing.Optional[PageUpdatePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Page]
            Return the updated Page
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}",
            method="PATCH",
            json={
                "activation_code": activation_code,
                "activation_type": activation_type,
                "archived": archived,
                "category": category,
                "conditions": conditions,
                "edit_url": edit_url,
                "key": key,
                "name": name,
                "page_type": page_type,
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
                    Page,
                    parse_obj_as(
                        type_=Page,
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
