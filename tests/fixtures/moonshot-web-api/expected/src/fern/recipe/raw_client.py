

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
from ..types.http_validation_error import HttpValidationError
from ..types.recipe_response_model import RecipeResponseModel
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRecipeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_recipes(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        sort_by: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RecipeResponseModel]]:
        """
        Endpoint to retrieve all recipes from the database, with optional filters, sorting, and count inclusion.

        Parameters:
            ids (str, optional): Filter to retrieve recipes by list of comma separated recipe ids.
            tags (str, optional): Filter to retrieve recipes by tags.
            categories (str, optional): Filter to retrieve recipes by categories.
            sort_by (str, optional): Parameter to sort recipes by a specific field.
            count (bool, optional): Flag to indicate whether to include the count of recipes in the response.
            recipe_service (RecipeService): The service layer responsible for the retrieval logic.

        Returns:
            list[RecipeResponseModel]: A list of recipe, filtered, sorted, and with counts.

        Raises:
            HTTPException: 404 if no recipes are found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        ids : typing.Optional[str]
            Get recipes to query

        tags : typing.Optional[str]
            Filter recipes by tags

        categories : typing.Optional[str]
            Filter recipes by categories

        sort_by : typing.Optional[str]
            Sort recipes by a specific field

        count : typing.Optional[bool]
            Whether to include the count of recipes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RecipeResponseModel]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/recipes",
            method="GET",
            params={
                "ids": ids,
                "tags": tags,
                "categories": categories,
                "sort_by": sort_by,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RecipeResponseModel],
                    parse_obj_as(
                        type_=typing.List[RecipeResponseModel],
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

    def create_recipe(
        self,
        *,
        name: str,
        datasets: typing.Sequence[str],
        metrics: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        prompt_templates: typing.Optional[typing.Sequence[str]] = OMIT,
        attack_modules: typing.Optional[typing.Sequence[str]] = OMIT,
        grading_scale: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]] = OMIT,
        stats: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to add a new recipe to the database.

        Parameters:
            recipe_data (RecipeCreateDTO): The data transfer object containing the recipe details.
            recipe_service (RecipeService): The service layer responsible for the creation logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful creation of the recipe.

        Raises:
            HTTPException: 404 if the recipe cannot be created because the file is not found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        name : str

        datasets : typing.Sequence[str]

        metrics : typing.Sequence[str]

        id : typing.Optional[str]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        categories : typing.Optional[typing.Sequence[str]]

        prompt_templates : typing.Optional[typing.Sequence[str]]

        attack_modules : typing.Optional[typing.Sequence[str]]

        grading_scale : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]]

        stats : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/recipes",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "tags": tags,
                "categories": categories,
                "datasets": datasets,
                "prompt_templates": prompt_templates,
                "metrics": metrics,
                "attack_modules": attack_modules,
                "grading_scale": grading_scale,
                "stats": stats,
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

    def get_all_recipes_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Endpoint to retrieve all recipe names from the database.

        Parameters:
            recipe_service (RecipeService): The service layer responsible for retrieving recipe names.

        Returns:
            list[str]: A list of recipe names.

        Raises:
            HTTPException: 404 if no recipe names are found.
                           400 if there is a validation error with the provided data.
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
            "api/v1/recipes/name",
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

    def update_recipe(
        self,
        recipe_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        datasets: typing.Optional[typing.Sequence[str]] = OMIT,
        prompt_templates: typing.Optional[typing.Sequence[str]] = OMIT,
        metrics: typing.Optional[typing.Sequence[str]] = OMIT,
        attack_modules: typing.Optional[typing.Sequence[str]] = OMIT,
        grading_scale: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]] = OMIT,
        stats: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to update an existing recipe in the database by its ID.

        Parameters:
            recipe_data (RecipeCreateDTO): The data transfer object containing the updated recipe details.
            recipe_id (str): The unique identifier of the recipe to update.
            recipe_service (RecipeService): The service layer responsible for the update logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful update of the recipe.

        Raises:
            HTTPException: 404 if the recipe to be updated cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        recipe_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        categories : typing.Optional[typing.Sequence[str]]

        datasets : typing.Optional[typing.Sequence[str]]

        prompt_templates : typing.Optional[typing.Sequence[str]]

        metrics : typing.Optional[typing.Sequence[str]]

        attack_modules : typing.Optional[typing.Sequence[str]]

        grading_scale : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]]

        stats : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/recipes/{encode_path_param(recipe_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "tags": tags,
                "categories": categories,
                "datasets": datasets,
                "prompt_templates": prompt_templates,
                "metrics": metrics,
                "attack_modules": attack_modules,
                "grading_scale": grading_scale,
                "stats": stats,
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

    def delete_recipe(
        self, recipe_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to delete a recipe from the database by its ID.

        Parameters:
            recipe_id (str): The unique identifier of the recipe to delete.
            recipe_service (RecipeService): The service layer responsible for the deletion logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful deletion of the recipe.

        Raises:
            HTTPException: 404 if the recipe to be deleted cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        recipe_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/recipes/{encode_path_param(recipe_id)}",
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


class AsyncRawRecipeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_recipes(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        sort_by: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RecipeResponseModel]]:
        """
        Endpoint to retrieve all recipes from the database, with optional filters, sorting, and count inclusion.

        Parameters:
            ids (str, optional): Filter to retrieve recipes by list of comma separated recipe ids.
            tags (str, optional): Filter to retrieve recipes by tags.
            categories (str, optional): Filter to retrieve recipes by categories.
            sort_by (str, optional): Parameter to sort recipes by a specific field.
            count (bool, optional): Flag to indicate whether to include the count of recipes in the response.
            recipe_service (RecipeService): The service layer responsible for the retrieval logic.

        Returns:
            list[RecipeResponseModel]: A list of recipe, filtered, sorted, and with counts.

        Raises:
            HTTPException: 404 if no recipes are found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        ids : typing.Optional[str]
            Get recipes to query

        tags : typing.Optional[str]
            Filter recipes by tags

        categories : typing.Optional[str]
            Filter recipes by categories

        sort_by : typing.Optional[str]
            Sort recipes by a specific field

        count : typing.Optional[bool]
            Whether to include the count of recipes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RecipeResponseModel]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/recipes",
            method="GET",
            params={
                "ids": ids,
                "tags": tags,
                "categories": categories,
                "sort_by": sort_by,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RecipeResponseModel],
                    parse_obj_as(
                        type_=typing.List[RecipeResponseModel],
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

    async def create_recipe(
        self,
        *,
        name: str,
        datasets: typing.Sequence[str],
        metrics: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        prompt_templates: typing.Optional[typing.Sequence[str]] = OMIT,
        attack_modules: typing.Optional[typing.Sequence[str]] = OMIT,
        grading_scale: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]] = OMIT,
        stats: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to add a new recipe to the database.

        Parameters:
            recipe_data (RecipeCreateDTO): The data transfer object containing the recipe details.
            recipe_service (RecipeService): The service layer responsible for the creation logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful creation of the recipe.

        Raises:
            HTTPException: 404 if the recipe cannot be created because the file is not found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        name : str

        datasets : typing.Sequence[str]

        metrics : typing.Sequence[str]

        id : typing.Optional[str]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        categories : typing.Optional[typing.Sequence[str]]

        prompt_templates : typing.Optional[typing.Sequence[str]]

        attack_modules : typing.Optional[typing.Sequence[str]]

        grading_scale : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]]

        stats : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/recipes",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "tags": tags,
                "categories": categories,
                "datasets": datasets,
                "prompt_templates": prompt_templates,
                "metrics": metrics,
                "attack_modules": attack_modules,
                "grading_scale": grading_scale,
                "stats": stats,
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

    async def get_all_recipes_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Endpoint to retrieve all recipe names from the database.

        Parameters:
            recipe_service (RecipeService): The service layer responsible for retrieving recipe names.

        Returns:
            list[str]: A list of recipe names.

        Raises:
            HTTPException: 404 if no recipe names are found.
                           400 if there is a validation error with the provided data.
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
            "api/v1/recipes/name",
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

    async def update_recipe(
        self,
        recipe_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        datasets: typing.Optional[typing.Sequence[str]] = OMIT,
        prompt_templates: typing.Optional[typing.Sequence[str]] = OMIT,
        metrics: typing.Optional[typing.Sequence[str]] = OMIT,
        attack_modules: typing.Optional[typing.Sequence[str]] = OMIT,
        grading_scale: typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]] = OMIT,
        stats: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to update an existing recipe in the database by its ID.

        Parameters:
            recipe_data (RecipeCreateDTO): The data transfer object containing the updated recipe details.
            recipe_id (str): The unique identifier of the recipe to update.
            recipe_service (RecipeService): The service layer responsible for the update logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful update of the recipe.

        Raises:
            HTTPException: 404 if the recipe to be updated cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        recipe_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        categories : typing.Optional[typing.Sequence[str]]

        datasets : typing.Optional[typing.Sequence[str]]

        prompt_templates : typing.Optional[typing.Sequence[str]]

        metrics : typing.Optional[typing.Sequence[str]]

        attack_modules : typing.Optional[typing.Sequence[str]]

        grading_scale : typing.Optional[typing.Dict[str, typing.Optional[typing.Sequence[int]]]]

        stats : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/recipes/{encode_path_param(recipe_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "tags": tags,
                "categories": categories,
                "datasets": datasets,
                "prompt_templates": prompt_templates,
                "metrics": metrics,
                "attack_modules": attack_modules,
                "grading_scale": grading_scale,
                "stats": stats,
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

    async def delete_recipe(
        self, recipe_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Endpoint to delete a recipe from the database by its ID.

        Parameters:
            recipe_id (str): The unique identifier of the recipe to delete.
            recipe_service (RecipeService): The service layer responsible for the deletion logic.

        Returns:
            dict[str, str]: A dictionary with a message indicating the successful deletion of the recipe.

        Raises:
            HTTPException: 404 if the recipe to be deleted cannot be found.
                           400 if there is a validation error with the provided data.
                           500 for any other internal server error.

        Parameters
        ----------
        recipe_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/recipes/{encode_path_param(recipe_id)}",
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
