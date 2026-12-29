

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bookmark_arguments import BookmarkArguments
from ..types.http_validation_error import HttpValidationError
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBookmarkClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_bookmarks(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BookmarkArguments]]:
        """
        Retrieve all bookmarks or a specific bookmark by name from the database.

        Args:
            name: The name of the bookmark to retrieve. If None, all bookmarks are retrieved.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A list of bookmarks or a single bookmark if a name is provided.

        Raises:
            HTTPException: An error occurred while retrieving bookmarks.

        Parameters
        ----------
        name : typing.Optional[str]
            Name of the bookmark to query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BookmarkArguments]]
            List of all bookmarks or a specific bookmark by name
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="GET",
            params={
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BookmarkArguments],
                    parse_obj_as(
                        type_=typing.List[BookmarkArguments],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def insert_bookmark(
        self,
        *,
        name: str,
        prompt: str,
        prepared_prompt: str,
        response: str,
        id: typing.Optional[int] = OMIT,
        context_strategy: typing.Optional[str] = OMIT,
        prompt_template: typing.Optional[str] = OMIT,
        attack_module: typing.Optional[str] = OMIT,
        metric: typing.Optional[str] = OMIT,
        bookmark_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Insert a new bookmark into the database.

        Args:
            bookmark_data: The data of the bookmark to be added.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A dictionary with a message indicating successful insertion.

        Raises:
            HTTPException: An error occurred while inserting the bookmark.

        Parameters
        ----------
        name : str

        prompt : str

        prepared_prompt : str

        response : str

        id : typing.Optional[int]

        context_strategy : typing.Optional[str]

        prompt_template : typing.Optional[str]

        attack_module : typing.Optional[str]

        metric : typing.Optional[str]

        bookmark_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Bookmark data added to the database
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "prompt": prompt,
                "prepared_prompt": prepared_prompt,
                "response": response,
                "context_strategy": context_strategy,
                "prompt_template": prompt_template,
                "attack_module": attack_module,
                "metric": metric,
                "bookmark_time": bookmark_time,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_bookmark(
        self,
        *,
        all_: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Delete a specific bookmark by name or all bookmarks from the database.

        Args:
            all: A flag indicating whether to delete all bookmarks.
            name: The name of the bookmark to delete. If 'all' is False and 'name' is None, no bookmark will be deleted.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A dictionary with a message indicating successful deletion or an error message.

        Raises:
            HTTPException: An error occurred while deleting the bookmark(s).

        Parameters
        ----------
        all_ : typing.Optional[bool]
            Flag to delete all bookmarks

        name : typing.Optional[str]
            Name of the bookmark to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Bookmark data deleted from the database
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="DELETE",
            params={
                "all": all_,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def export_bookbookmarks(
        self, *, export_file_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Export bookmarks to a JSON file with a given file name.

        Args:
            export_file_name: The name of the file to export the bookmarks to.z
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A string with the path to the exported file or an error message.

        Parameters
        ----------
        export_file_name : typing.Optional[str]
            Name of the exported file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Exporting Bookmark to JSON file
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks/export",
            method="POST",
            params={
                "export_file_name": export_file_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawBookmarkClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_bookmarks(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BookmarkArguments]]:
        """
        Retrieve all bookmarks or a specific bookmark by name from the database.

        Args:
            name: The name of the bookmark to retrieve. If None, all bookmarks are retrieved.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A list of bookmarks or a single bookmark if a name is provided.

        Raises:
            HTTPException: An error occurred while retrieving bookmarks.

        Parameters
        ----------
        name : typing.Optional[str]
            Name of the bookmark to query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BookmarkArguments]]
            List of all bookmarks or a specific bookmark by name
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="GET",
            params={
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BookmarkArguments],
                    parse_obj_as(
                        type_=typing.List[BookmarkArguments],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def insert_bookmark(
        self,
        *,
        name: str,
        prompt: str,
        prepared_prompt: str,
        response: str,
        id: typing.Optional[int] = OMIT,
        context_strategy: typing.Optional[str] = OMIT,
        prompt_template: typing.Optional[str] = OMIT,
        attack_module: typing.Optional[str] = OMIT,
        metric: typing.Optional[str] = OMIT,
        bookmark_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Insert a new bookmark into the database.

        Args:
            bookmark_data: The data of the bookmark to be added.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A dictionary with a message indicating successful insertion.

        Raises:
            HTTPException: An error occurred while inserting the bookmark.

        Parameters
        ----------
        name : str

        prompt : str

        prepared_prompt : str

        response : str

        id : typing.Optional[int]

        context_strategy : typing.Optional[str]

        prompt_template : typing.Optional[str]

        attack_module : typing.Optional[str]

        metric : typing.Optional[str]

        bookmark_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Bookmark data added to the database
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "prompt": prompt,
                "prepared_prompt": prepared_prompt,
                "response": response,
                "context_strategy": context_strategy,
                "prompt_template": prompt_template,
                "attack_module": attack_module,
                "metric": metric,
                "bookmark_time": bookmark_time,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_bookmark(
        self,
        *,
        all_: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Delete a specific bookmark by name or all bookmarks from the database.

        Args:
            all: A flag indicating whether to delete all bookmarks.
            name: The name of the bookmark to delete. If 'all' is False and 'name' is None, no bookmark will be deleted.
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A dictionary with a message indicating successful deletion or an error message.

        Raises:
            HTTPException: An error occurred while deleting the bookmark(s).

        Parameters
        ----------
        all_ : typing.Optional[bool]
            Flag to delete all bookmarks

        name : typing.Optional[str]
            Name of the bookmark to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Bookmark data deleted from the database
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks",
            method="DELETE",
            params={
                "all": all_,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def export_bookbookmarks(
        self, *, export_file_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Export bookmarks to a JSON file with a given file name.

        Args:
            export_file_name: The name of the file to export the bookmarks to.z
            bookmark_service: The service responsible for bookmark operations.

        Returns:
            A string with the path to the exported file or an error message.

        Parameters
        ----------
        export_file_name : typing.Optional[str]
            Name of the exported file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Exporting Bookmark to JSON file
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/bookmarks/export",
            method="POST",
            params={
                "export_file_name": export_file_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
