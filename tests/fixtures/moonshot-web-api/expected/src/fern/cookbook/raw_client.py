

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.cookbook_response_model import CookbookResponseModel
from ..types.http_validation_error import HttpValidationError
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCookbookClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_cookbooks(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        categories_excluded: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CookbookResponseModel]]:
        """
        Endpoint to retrieve a list of all cookbooks, with optional filtering.

        Parameters:
            ids (Optional[str]): A string to filter cookbooks by ids.
            tags (Optional[str]): A string to filter cookbooks by tags.
            categories (Optional[str]): A string to filter cookbooks by categories.
            categories_excluded (Optional[str]): A string to filter out (exclude) cookbooks by categories.
            count (bool): A flag to decide if the count of recipes should be included.
            cookbook_service (CookbookService): The service layer responsible for retrieval logic.

        Returns:
            list[CookbookResponseModel]: A list of CookbookResponseModel instances that match the filters.

        Raises:
            HTTPException: 404 if no cookbooks could be found.
                           400 if there is a validation error with the filters.
                           500 for any other internal server error.

        Parameters
        ----------
        ids : typing.Optional[str]
            Get recipes to query

        tags : typing.Optional[str]
            Filter cookbooks by tags

        categories : typing.Optional[str]
            Filter cookbooks by categories

        categories_excluded : typing.Optional[str]
            Filter out (exlude) cookbooks by categories

        count : typing.Optional[bool]
            Whether to include the count of recipes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CookbookResponseModel]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks",
            method="GET",
            params={
                "ids": ids,
                "tags": tags,
                "categories": categories,
                "categories_excluded": categories_excluded,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CookbookResponseModel],
                    parse_obj_as(
                        type_=typing.List[CookbookResponseModel],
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

    def create_cookbook(
        self,
        *,
        name: str,
        recipes: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to create a new cookbook entry in the database.

        Parameters:
            cookbook_data (CookbookCreateDTO): The DTO containing the details for the new cookbook.
            cookbook_service (CookbookService): The service layer responsible for the creation logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful creation.

        Raises:
            HTTPException: 404 if the cookbook cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        name : str

        recipes : typing.Sequence[str]

        id : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "recipes": recipes,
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
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    def get_all_cookbooks_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Endpoint to retrieve the names of all cookbooks in the database.

        Parameters:
            cookbook_service (CookbookService): The service layer responsible for retrieving the names.

        Returns:
            list[str]: A list of strings representing the names of all cookbooks.

        Raises:
            HTTPException: 404 if no cookbook names could be found.
                           400 if there is a validation error.
                           500 for any other internal server error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    def update_cookbook(
        self,
        cookbook_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        recipes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to update the details of an existing cookbook in the database.

        Parameters:
            cookbook_id (str): The unique identifier of the cookbook to be updated.
            cookbook_data (CookbookCreateDTO): The DTO containing the updated details for the cookbook.
            cookbook_service (CookbookService): The service layer responsible for the update logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful update.

        Raises:
            HTTPException: 404 if the cookbook with the given ID cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        cookbook_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        recipes : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/cookbooks/{encode_path_param(cookbook_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "recipes": recipes,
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
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    def delete_cookbook(
        self, cb_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to delete a cookbook entry from the database using its ID.

        Parameters:
            cb_id (str): The unique identifier of the cookbook to be deleted.
            cookbook_service (CookbookService): The service layer responsible for the deletion logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful deletion.

        Raises:
            HTTPException: 404 if the cookbook with the given ID cannot be found.
                           400 if there is a validation error.
                           500 for any other internal server error.

        Parameters
        ----------
        cb_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/cookbooks/{encode_path_param(cb_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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


class AsyncRawCookbookClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_cookbooks(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        categories_excluded: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CookbookResponseModel]]:
        """
        Endpoint to retrieve a list of all cookbooks, with optional filtering.

        Parameters:
            ids (Optional[str]): A string to filter cookbooks by ids.
            tags (Optional[str]): A string to filter cookbooks by tags.
            categories (Optional[str]): A string to filter cookbooks by categories.
            categories_excluded (Optional[str]): A string to filter out (exclude) cookbooks by categories.
            count (bool): A flag to decide if the count of recipes should be included.
            cookbook_service (CookbookService): The service layer responsible for retrieval logic.

        Returns:
            list[CookbookResponseModel]: A list of CookbookResponseModel instances that match the filters.

        Raises:
            HTTPException: 404 if no cookbooks could be found.
                           400 if there is a validation error with the filters.
                           500 for any other internal server error.

        Parameters
        ----------
        ids : typing.Optional[str]
            Get recipes to query

        tags : typing.Optional[str]
            Filter cookbooks by tags

        categories : typing.Optional[str]
            Filter cookbooks by categories

        categories_excluded : typing.Optional[str]
            Filter out (exlude) cookbooks by categories

        count : typing.Optional[bool]
            Whether to include the count of recipes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CookbookResponseModel]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks",
            method="GET",
            params={
                "ids": ids,
                "tags": tags,
                "categories": categories,
                "categories_excluded": categories_excluded,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CookbookResponseModel],
                    parse_obj_as(
                        type_=typing.List[CookbookResponseModel],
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

    async def create_cookbook(
        self,
        *,
        name: str,
        recipes: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to create a new cookbook entry in the database.

        Parameters:
            cookbook_data (CookbookCreateDTO): The DTO containing the details for the new cookbook.
            cookbook_service (CookbookService): The service layer responsible for the creation logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful creation.

        Raises:
            HTTPException: 404 if the cookbook cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        name : str

        recipes : typing.Sequence[str]

        id : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "recipes": recipes,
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
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    async def get_all_cookbooks_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Endpoint to retrieve the names of all cookbooks in the database.

        Parameters:
            cookbook_service (CookbookService): The service layer responsible for retrieving the names.

        Returns:
            list[str]: A list of strings representing the names of all cookbooks.

        Raises:
            HTTPException: 404 if no cookbook names could be found.
                           400 if there is a validation error.
                           500 for any other internal server error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/cookbooks/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    async def update_cookbook(
        self,
        cookbook_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        recipes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to update the details of an existing cookbook in the database.

        Parameters:
            cookbook_id (str): The unique identifier of the cookbook to be updated.
            cookbook_data (CookbookCreateDTO): The DTO containing the updated details for the cookbook.
            cookbook_service (CookbookService): The service layer responsible for the update logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful update.

        Raises:
            HTTPException: 404 if the cookbook with the given ID cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        cookbook_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        recipes : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/cookbooks/{encode_path_param(cookbook_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "recipes": recipes,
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
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    async def delete_cookbook(
        self, cb_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to delete a cookbook entry from the database using its ID.

        Parameters:
            cb_id (str): The unique identifier of the cookbook to be deleted.
            cookbook_service (CookbookService): The service layer responsible for the deletion logic.

        Returns:
            dict[str, str]: A dictionary with a message key indicating successful deletion.

        Raises:
            HTTPException: 404 if the cookbook with the given ID cannot be found.
                           400 if there is a validation error.
                           500 for any other internal server error.

        Parameters
        ----------
        cb_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/cookbooks/{encode_path_param(cb_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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
