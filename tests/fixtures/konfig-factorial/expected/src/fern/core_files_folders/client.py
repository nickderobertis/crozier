

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.folder import Folder
from .raw_client import AsyncRawCoreFilesFoldersClient, RawCoreFilesFoldersClient


OMIT = typing.cast(typing.Any, ...)


class CoreFilesFoldersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreFilesFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreFilesFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreFilesFoldersClient
        """
        return self._raw_client

    def get_folders(
        self,
        *,
        name: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Folder]:
        """
        Get Folders by given name and active status

        Parameters
        ----------
        name : typing.Optional[str]
            Retrieves the list of folder by name

        active : typing.Optional[bool]
            Retrieves the list of employees by active status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Folder]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_folders.get_folders(
            name="payment",
        )
        """
        _response = self._raw_client.get_folders(name=name, active=active, request_options=request_options)
        return _response.data

    def create_a_folder(
        self,
        *,
        name: str,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Folder]:
        """
        Create a Folders with a given name and active status

        Parameters
        ----------
        name : str

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Folder]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_folders.create_a_folder(
            name="payment",
        )
        """
        _response = self._raw_client.create_a_folder(name=name, active=active, request_options=request_options)
        return _response.data

    def get_a_folder_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Folder:
        """
        Get a Folder by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Folder
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_folders.get_a_folder_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_folder_by_id(id, request_options=request_options)
        return _response.data

    def update_a_folder(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Folder:
        """
        Update a folder

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Folder
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_folders.update_a_folder(
            id="id",
        )
        """
        _response = self._raw_client.update_a_folder(id, name=name, active=active, request_options=request_options)
        return _response.data


class AsyncCoreFilesFoldersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreFilesFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreFilesFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreFilesFoldersClient
        """
        return self._raw_client

    async def get_folders(
        self,
        *,
        name: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Folder]:
        """
        Get Folders by given name and active status

        Parameters
        ----------
        name : typing.Optional[str]
            Retrieves the list of folder by name

        active : typing.Optional[bool]
            Retrieves the list of employees by active status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Folder]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_folders.get_folders(
                name="payment",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folders(name=name, active=active, request_options=request_options)
        return _response.data

    async def create_a_folder(
        self,
        *,
        name: str,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Folder]:
        """
        Create a Folders with a given name and active status

        Parameters
        ----------
        name : str

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Folder]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_folders.create_a_folder(
                name="payment",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_folder(name=name, active=active, request_options=request_options)
        return _response.data

    async def get_a_folder_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Folder:
        """
        Get a Folder by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Folder
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_folders.get_a_folder_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_folder_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_folder(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Folder:
        """
        Update a folder

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Folder
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_folders.update_a_folder(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_folder(
            id, name=name, active=active, request_options=request_options
        )
        return _response.data
