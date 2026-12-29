

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.recipe_response_model import RecipeResponseModel
from .raw_client import AsyncRawRecipeClient, RawRecipeClient


OMIT = typing.cast(typing.Any, ...)


class RecipeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRecipeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRecipeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRecipeClient
        """
        return self._raw_client

    def get_all_recipes(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        sort_by: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RecipeResponseModel]:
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
        typing.List[RecipeResponseModel]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.recipe.get_all_recipes()
        """
        _response = self._raw_client.get_all_recipes(
            ids=ids, tags=tags, categories=categories, sort_by=sort_by, count=count, request_options=request_options
        )
        return _response.data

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
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.recipe.create_recipe(
            name="name",
            datasets=["datasets"],
            metrics=["metrics"],
        )
        """
        _response = self._raw_client.create_recipe(
            name=name,
            datasets=datasets,
            metrics=metrics,
            id=id,
            description=description,
            tags=tags,
            categories=categories,
            prompt_templates=prompt_templates,
            attack_modules=attack_modules,
            grading_scale=grading_scale,
            stats=stats,
            request_options=request_options,
        )
        return _response.data

    def get_all_recipes_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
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
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.recipe.get_all_recipes_name()
        """
        _response = self._raw_client.get_all_recipes_name(request_options=request_options)
        return _response.data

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
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.recipe.update_recipe(
            recipe_id="recipe_id",
        )
        """
        _response = self._raw_client.update_recipe(
            recipe_id,
            id=id,
            name=name,
            description=description,
            tags=tags,
            categories=categories,
            datasets=datasets,
            prompt_templates=prompt_templates,
            metrics=metrics,
            attack_modules=attack_modules,
            grading_scale=grading_scale,
            stats=stats,
            request_options=request_options,
        )
        return _response.data

    def delete_recipe(
        self, recipe_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.recipe.delete_recipe(
            recipe_id="recipe_id",
        )
        """
        _response = self._raw_client.delete_recipe(recipe_id, request_options=request_options)
        return _response.data


class AsyncRecipeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRecipeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRecipeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRecipeClient
        """
        return self._raw_client

    async def get_all_recipes(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        sort_by: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RecipeResponseModel]:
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
        typing.List[RecipeResponseModel]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.recipe.get_all_recipes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_recipes(
            ids=ids, tags=tags, categories=categories, sort_by=sort_by, count=count, request_options=request_options
        )
        return _response.data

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
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.recipe.create_recipe(
                name="name",
                datasets=["datasets"],
                metrics=["metrics"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_recipe(
            name=name,
            datasets=datasets,
            metrics=metrics,
            id=id,
            description=description,
            tags=tags,
            categories=categories,
            prompt_templates=prompt_templates,
            attack_modules=attack_modules,
            grading_scale=grading_scale,
            stats=stats,
            request_options=request_options,
        )
        return _response.data

    async def get_all_recipes_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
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
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.recipe.get_all_recipes_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_recipes_name(request_options=request_options)
        return _response.data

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
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.recipe.update_recipe(
                recipe_id="recipe_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_recipe(
            recipe_id,
            id=id,
            name=name,
            description=description,
            tags=tags,
            categories=categories,
            datasets=datasets,
            prompt_templates=prompt_templates,
            metrics=metrics,
            attack_modules=attack_modules,
            grading_scale=grading_scale,
            stats=stats,
            request_options=request_options,
        )
        return _response.data

    async def delete_recipe(
        self, recipe_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.recipe.delete_recipe(
                recipe_id="recipe_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_recipe(recipe_id, request_options=request_options)
        return _response.data
