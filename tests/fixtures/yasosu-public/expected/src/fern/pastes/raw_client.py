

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
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.create_paste_response import CreatePasteResponse
from ..types.get_paste_model import GetPasteModel
from ..types.problem_details_response import ProblemDetailsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPastesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_paste(
        self,
        *,
        content: str,
        url: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[int] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePasteResponse]:
        """
        Creates a new paste for the current user
        ### URL Shortening
        Provide a valid URL in the `content` field to create a shortened URL paste:
        - It will redirect the user to the target URL when accessed from the browser
        - The `contentType` will be set to `url`
        > [!note]
        A valid URL is defined by the [WHATWG URL Specification](https://url.spec.whatwg.org/)<br />
        Only **HTTP** and **HTTPS** protocols are allowed

        Parameters
        ----------
        content : str
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            When providing a URL, it will be automatically detected and treated as a shortened URL paste.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it.
            Will be generated if not specified. Must not be used by existing paste

        expiration_time : typing.Optional[int]
            Expiration time in seconds. If not specified, paste will not expire

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatePasteResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "pub/records",
            method="POST",
            json={
                "url": url,
                "expirationTime": expiration_time,
                "codeLanguage": code_language,
                "content": content,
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
                    CreatePasteResponse,
                    parse_obj_as(
                        type_=CreatePasteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def get_paste(
        self, url: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetPasteModel]:
        """
        Returns a paste with the specified URL

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetPasteModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPasteModel,
                    parse_obj_as(
                        type_=GetPasteModel,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def delete_paste(self, url: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Deletes a paste that belongs to the current user

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def update_paste(
        self,
        url_path_param: str,
        *,
        url: typing.Optional[str] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePasteResponse]:
        """
        Updates a paste that belongs to the current user. Only pastes with `contentType=text` can be updated.
        At least one field must be not null for a successful response

        Parameters
        ----------
        url_path_param : str

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        content : typing.Optional[str]
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatePasteResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url_path_param)}",
            method="PATCH",
            json={
                "url": url,
                "codeLanguage": code_language,
                "content": content,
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
                    CreatePasteResponse,
                    parse_obj_as(
                        type_=CreatePasteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 429:
                raise TooManyRequestsError(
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


class AsyncRawPastesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_paste(
        self,
        *,
        content: str,
        url: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[int] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreatePasteResponse]:
        """
        Creates a new paste for the current user
        ### URL Shortening
        Provide a valid URL in the `content` field to create a shortened URL paste:
        - It will redirect the user to the target URL when accessed from the browser
        - The `contentType` will be set to `url`
        > [!note]
        A valid URL is defined by the [WHATWG URL Specification](https://url.spec.whatwg.org/)<br />
        Only **HTTP** and **HTTPS** protocols are allowed

        Parameters
        ----------
        content : str
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            When providing a URL, it will be automatically detected and treated as a shortened URL paste.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it.
            Will be generated if not specified. Must not be used by existing paste

        expiration_time : typing.Optional[int]
            Expiration time in seconds. If not specified, paste will not expire

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatePasteResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "pub/records",
            method="POST",
            json={
                "url": url,
                "expirationTime": expiration_time,
                "codeLanguage": code_language,
                "content": content,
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
                    CreatePasteResponse,
                    parse_obj_as(
                        type_=CreatePasteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def get_paste(
        self, url: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetPasteModel]:
        """
        Returns a paste with the specified URL

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetPasteModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPasteModel,
                    parse_obj_as(
                        type_=GetPasteModel,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetailsResponse,
                        parse_obj_as(
                            type_=ProblemDetailsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def delete_paste(
        self, url: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes a paste that belongs to the current user

        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def update_paste(
        self,
        url_path_param: str,
        *,
        url: typing.Optional[str] = OMIT,
        code_language: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreatePasteResponse]:
        """
        Updates a paste that belongs to the current user. Only pastes with `contentType=text` can be updated.
        At least one field must be not null for a successful response

        Parameters
        ----------
        url_path_param : str

        url : typing.Optional[str]
            The URL of the paste, which can be used to access it

        code_language : typing.Optional[str]
            Optional code language for syntax highlighting

        content : typing.Optional[str]
            Content of the paste. Can be plain text or a valid URL for URL shortening.
            > [!note]
            The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatePasteResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pub/records/{encode_path_param(url_path_param)}",
            method="PATCH",
            json={
                "url": url,
                "codeLanguage": code_language,
                "content": content,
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
                    CreatePasteResponse,
                    parse_obj_as(
                        type_=CreatePasteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 429:
                raise TooManyRequestsError(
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
