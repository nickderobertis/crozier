

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.news_v1list_news_response import NewsV1ListNewsResponse
from ..types.news_v1mark_news_viewed_response import NewsV1MarkNewsViewedResponse
from ..types.news_v1news import NewsV1News
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNewsserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listnews(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NewsV1ListNewsResponse]:
        """
        List news with pagination.

         Default page size is 15, maximum is 50.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of news to return. The service may return fewer than
             this value.
             If unspecified, at most 15 news will be returned.
             The maximum value is 50; values above 50 will be coerced to 50.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListBooks` call.
             Provide this to retrieve the subsequent page.

             When paginating, all other parameters provided to `ListBooks` must match
             the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NewsV1ListNewsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/news",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1ListNewsResponse,
                    parse_obj_as(
                        type_=NewsV1ListNewsResponse,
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

    def createnews(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NewsV1News]:
        """
        Create a news entry. Requires admin privileges.

         Preview image is stored as WebP. Broadcasts a notification to all users.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): storage or database failure

        Parameters
        ----------
        title : typing.Optional[str]

        content : typing.Optional[str]

        preview : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NewsV1News]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/news",
            method="POST",
            json={
                "title": title,
                "content": content,
                "preview": preview,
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
                    NewsV1News,
                    parse_obj_as(
                        type_=NewsV1News,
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

    def getnews(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[NewsV1News]:
        """
        Get a specific news entry by ID.

         Errors:
           - NOT_FOUND (404): news not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NewsV1News]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1News,
                    parse_obj_as(
                        type_=NewsV1News,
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

    def deletenews(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Delete a news entry by ID. Requires admin privileges.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    def marknewsviewed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NewsV1MarkNewsViewedResponse]:
        """
        Mark a news item as viewed by the authenticated user. Increments view count once per user.
         Returns the updated view count.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NewsV1MarkNewsViewedResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}/views",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1MarkNewsViewedResponse,
                    parse_obj_as(
                        type_=NewsV1MarkNewsViewedResponse,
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


class AsyncRawNewsserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listnews(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NewsV1ListNewsResponse]:
        """
        List news with pagination.

         Default page size is 15, maximum is 50.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of news to return. The service may return fewer than
             this value.
             If unspecified, at most 15 news will be returned.
             The maximum value is 50; values above 50 will be coerced to 50.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListBooks` call.
             Provide this to retrieve the subsequent page.

             When paginating, all other parameters provided to `ListBooks` must match
             the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NewsV1ListNewsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/news",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1ListNewsResponse,
                    parse_obj_as(
                        type_=NewsV1ListNewsResponse,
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

    async def createnews(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NewsV1News]:
        """
        Create a news entry. Requires admin privileges.

         Preview image is stored as WebP. Broadcasts a notification to all users.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): storage or database failure

        Parameters
        ----------
        title : typing.Optional[str]

        content : typing.Optional[str]

        preview : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NewsV1News]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/news",
            method="POST",
            json={
                "title": title,
                "content": content,
                "preview": preview,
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
                    NewsV1News,
                    parse_obj_as(
                        type_=NewsV1News,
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

    async def getnews(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NewsV1News]:
        """
        Get a specific news entry by ID.

         Errors:
           - NOT_FOUND (404): news not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NewsV1News]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1News,
                    parse_obj_as(
                        type_=NewsV1News,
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

    async def deletenews(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Delete a news entry by ID. Requires admin privileges.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    async def marknewsviewed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NewsV1MarkNewsViewedResponse]:
        """
        Mark a news item as viewed by the authenticated user. Increments view count once per user.
         Returns the updated view count.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NewsV1MarkNewsViewedResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/news/{encode_path_param(id)}/views",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NewsV1MarkNewsViewedResponse,
                    parse_obj_as(
                        type_=NewsV1MarkNewsViewedResponse,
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
