

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bookmark_arguments import BookmarkArguments
from .raw_client import AsyncRawBookmarkClient, RawBookmarkClient


OMIT = typing.cast(typing.Any, ...)


class BookmarkClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBookmarkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBookmarkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBookmarkClient
        """
        return self._raw_client

    def get_all_bookmarks(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BookmarkArguments]:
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
        typing.List[BookmarkArguments]
            List of all bookmarks or a specific bookmark by name

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.bookmark.get_all_bookmarks()
        """
        _response = self._raw_client.get_all_bookmarks(name=name, request_options=request_options)
        return _response.data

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
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Bookmark data added to the database

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.bookmark.insert_bookmark(
            name="name",
            prompt="prompt",
            prepared_prompt="prepared_prompt",
            response="response",
        )
        """
        _response = self._raw_client.insert_bookmark(
            name=name,
            prompt=prompt,
            prepared_prompt=prepared_prompt,
            response=response,
            id=id,
            context_strategy=context_strategy,
            prompt_template=prompt_template,
            attack_module=attack_module,
            metric=metric,
            bookmark_time=bookmark_time,
            request_options=request_options,
        )
        return _response.data

    def delete_bookmark(
        self,
        *,
        all_: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Bookmark data deleted from the database

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.bookmark.delete_bookmark()
        """
        _response = self._raw_client.delete_bookmark(all_=all_, name=name, request_options=request_options)
        return _response.data

    def export_bookbookmarks(
        self, *, export_file_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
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
        str
            Exporting Bookmark to JSON file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.bookmark.export_bookbookmarks()
        """
        _response = self._raw_client.export_bookbookmarks(
            export_file_name=export_file_name, request_options=request_options
        )
        return _response.data


class AsyncBookmarkClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBookmarkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBookmarkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBookmarkClient
        """
        return self._raw_client

    async def get_all_bookmarks(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BookmarkArguments]:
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
        typing.List[BookmarkArguments]
            List of all bookmarks or a specific bookmark by name

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bookmark.get_all_bookmarks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_bookmarks(name=name, request_options=request_options)
        return _response.data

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
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Bookmark data added to the database

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bookmark.insert_bookmark(
                name="name",
                prompt="prompt",
                prepared_prompt="prepared_prompt",
                response="response",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.insert_bookmark(
            name=name,
            prompt=prompt,
            prepared_prompt=prepared_prompt,
            response=response,
            id=id,
            context_strategy=context_strategy,
            prompt_template=prompt_template,
            attack_module=attack_module,
            metric=metric,
            bookmark_time=bookmark_time,
            request_options=request_options,
        )
        return _response.data

    async def delete_bookmark(
        self,
        *,
        all_: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Bookmark data deleted from the database

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bookmark.delete_bookmark()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bookmark(all_=all_, name=name, request_options=request_options)
        return _response.data

    async def export_bookbookmarks(
        self, *, export_file_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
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
        str
            Exporting Bookmark to JSON file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bookmark.export_bookbookmarks()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_bookbookmarks(
            export_file_name=export_file_name, request_options=request_options
        )
        return _response.data
