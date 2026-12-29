

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.library_response_dto import LibraryResponseDto
from ..types.library_stats_response_dto import LibraryStatsResponseDto
from ..types.validate_library_response_dto import ValidateLibraryResponseDto
from .raw_client import AsyncRawLibrariesClient, RawLibrariesClient


OMIT = typing.cast(typing.Any, ...)


class LibrariesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLibrariesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLibrariesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLibrariesClient
        """
        return self._raw_client

    def get_all_libraries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LibraryResponseDto]:
        """
        Retrieve a list of external libraries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LibraryResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.get_all_libraries()
        """
        _response = self._raw_client.get_all_libraries(request_options=request_options)
        return _response.data

    def create_library(
        self,
        *,
        owner_id: str,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryResponseDto:
        """
        Create a new external library.

        Parameters
        ----------
        owner_id : str
            Owner user ID

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.create_library(
            owner_id="ownerId",
        )
        """
        _response = self._raw_client.create_library(
            owner_id=owner_id,
            exclusion_patterns=exclusion_patterns,
            import_paths=import_paths,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def get_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LibraryResponseDto:
        """
        Retrieve an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.get_library(
            id="id",
        )
        """
        _response = self._raw_client.get_library(id, request_options=request_options)
        return _response.data

    def update_library(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryResponseDto:
        """
        Update an existing external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.update_library(
            id="id",
        )
        """
        _response = self._raw_client.update_library(
            id,
            exclusion_patterns=exclusion_patterns,
            import_paths=import_paths,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def delete_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.delete_library(
            id="id",
        )
        """
        _response = self._raw_client.delete_library(id, request_options=request_options)
        return _response.data

    def scan_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queue a scan for the external library to find and import new assets.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.scan_library(
            id="id",
        )
        """
        _response = self._raw_client.scan_library(id, request_options=request_options)
        return _response.data

    def get_library_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryStatsResponseDto:
        """
        Retrieve statistics for a specific external library, including number of videos, images, and storage usage.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryStatsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.get_library_statistics(
            id="id",
        )
        """
        _response = self._raw_client.get_library_statistics(id, request_options=request_options)
        return _response.data

    def validate(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidateLibraryResponseDto:
        """
        Validate the settings of an external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths to validate (max 128)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateLibraryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.libraries.validate(
            id="id",
        )
        """
        _response = self._raw_client.validate(
            id, exclusion_patterns=exclusion_patterns, import_paths=import_paths, request_options=request_options
        )
        return _response.data


class AsyncLibrariesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLibrariesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLibrariesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLibrariesClient
        """
        return self._raw_client

    async def get_all_libraries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LibraryResponseDto]:
        """
        Retrieve a list of external libraries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LibraryResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.get_all_libraries()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_libraries(request_options=request_options)
        return _response.data

    async def create_library(
        self,
        *,
        owner_id: str,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryResponseDto:
        """
        Create a new external library.

        Parameters
        ----------
        owner_id : str
            Owner user ID

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.create_library(
                owner_id="ownerId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_library(
            owner_id=owner_id,
            exclusion_patterns=exclusion_patterns,
            import_paths=import_paths,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def get_library(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryResponseDto:
        """
        Retrieve an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.get_library(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_library(id, request_options=request_options)
        return _response.data

    async def update_library(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryResponseDto:
        """
        Update an existing external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.update_library(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_library(
            id,
            exclusion_patterns=exclusion_patterns,
            import_paths=import_paths,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def delete_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.delete_library(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_library(id, request_options=request_options)
        return _response.data

    async def scan_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queue a scan for the external library to find and import new assets.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.scan_library(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.scan_library(id, request_options=request_options)
        return _response.data

    async def get_library_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryStatsResponseDto:
        """
        Retrieve statistics for a specific external library, including number of videos, images, and storage usage.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryStatsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.get_library_statistics(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_library_statistics(id, request_options=request_options)
        return _response.data

    async def validate(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidateLibraryResponseDto:
        """
        Validate the settings of an external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths to validate (max 128)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateLibraryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.libraries.validate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate(
            id, exclusion_patterns=exclusion_patterns, import_paths=import_paths, request_options=request_options
        )
        return _response.data
