

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cookbook_response_model import CookbookResponseModel
from .raw_client import AsyncRawCookbookClient, RawCookbookClient


OMIT = typing.cast(typing.Any, ...)


class CookbookClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCookbookClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCookbookClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCookbookClient
        """
        return self._raw_client

    def get_all_cookbooks(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        categories_excluded: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CookbookResponseModel]:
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
        typing.List[CookbookResponseModel]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cookbook.get_all_cookbooks()
        """
        _response = self._raw_client.get_all_cookbooks(
            ids=ids,
            tags=tags,
            categories=categories,
            categories_excluded=categories_excluded,
            count=count,
            request_options=request_options,
        )
        return _response.data

    def create_cookbook(
        self,
        *,
        name: str,
        recipes: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cookbook.create_cookbook(
            name="name",
            recipes=["recipes"],
        )
        """
        _response = self._raw_client.create_cookbook(
            name=name, recipes=recipes, id=id, description=description, request_options=request_options
        )
        return _response.data

    def get_all_cookbooks_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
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
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cookbook.get_all_cookbooks_name()
        """
        _response = self._raw_client.get_all_cookbooks_name(request_options=request_options)
        return _response.data

    def update_cookbook(
        self,
        cookbook_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        recipes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cookbook.update_cookbook(
            cookbook_id="cookbook_id",
        )
        """
        _response = self._raw_client.update_cookbook(
            cookbook_id, id=id, name=name, description=description, recipes=recipes, request_options=request_options
        )
        return _response.data

    def delete_cookbook(
        self, cb_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cookbook.delete_cookbook(
            cb_id="cb_id",
        )
        """
        _response = self._raw_client.delete_cookbook(cb_id, request_options=request_options)
        return _response.data


class AsyncCookbookClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCookbookClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCookbookClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCookbookClient
        """
        return self._raw_client

    async def get_all_cookbooks(
        self,
        *,
        ids: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        categories: typing.Optional[str] = None,
        categories_excluded: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CookbookResponseModel]:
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
        typing.List[CookbookResponseModel]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cookbook.get_all_cookbooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cookbooks(
            ids=ids,
            tags=tags,
            categories=categories,
            categories_excluded=categories_excluded,
            count=count,
            request_options=request_options,
        )
        return _response.data

    async def create_cookbook(
        self,
        *,
        name: str,
        recipes: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
            await client.cookbook.create_cookbook(
                name="name",
                recipes=["recipes"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cookbook(
            name=name, recipes=recipes, id=id, description=description, request_options=request_options
        )
        return _response.data

    async def get_all_cookbooks_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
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
            await client.cookbook.get_all_cookbooks_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cookbooks_name(request_options=request_options)
        return _response.data

    async def update_cookbook(
        self,
        cookbook_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        recipes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
            await client.cookbook.update_cookbook(
                cookbook_id="cookbook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cookbook(
            cookbook_id, id=id, name=name, description=description, recipes=recipes, request_options=request_options
        )
        return _response.data

    async def delete_cookbook(
        self, cb_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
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
            await client.cookbook.delete_cookbook(
                cb_id="cb_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cookbook(cb_id, request_options=request_options)
        return _response.data
