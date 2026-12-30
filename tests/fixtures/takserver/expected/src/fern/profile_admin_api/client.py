

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_profile import ApiResponseListProfile
from ..types.api_response_list_profile_directory import ApiResponseListProfileDirectory
from ..types.api_response_list_profile_file import ApiResponseListProfileFile
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_profile import ApiResponseProfile
from ..types.api_response_profile_file import ApiResponseProfileFile
from .raw_client import AsyncRawProfileAdminApiClient, RawProfileAdminApiClient


OMIT = typing.cast(typing.Any, ...)


class ProfileAdminApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileAdminApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileAdminApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileAdminApiClient
        """
        return self._raw_client

    def get_profile(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseProfile:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseProfile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_profile(
            name="name",
        )
        """
        _response = self._raw_client.get_profile(name, request_options=request_options)
        return _response.data

    def create_profile(
        self,
        name: str,
        *,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.create_profile(
            name="name",
        )
        """
        _response = self._raw_client.create_profile(name, group=group, request_options=request_options)
        return _response.data

    def update_profile(
        self,
        name_: str,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        apply_on_enrollment: typing.Optional[bool] = OMIT,
        apply_on_connect: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        updated: typing.Optional[dt.datetime] = OMIT,
        tool: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name_ : str

        id : typing.Optional[int]

        name : typing.Optional[str]

        active : typing.Optional[bool]

        apply_on_enrollment : typing.Optional[bool]

        apply_on_connect : typing.Optional[bool]

        type : typing.Optional[str]

        updated : typing.Optional[dt.datetime]

        tool : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.update_profile(
            name_="name",
        )
        """
        _response = self._raw_client.update_profile(
            name_,
            id=id,
            name=name,
            active=active,
            apply_on_enrollment=apply_on_enrollment,
            apply_on_connect=apply_on_connect,
            type=type,
            updated=updated,
            tool=tool,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    def add_file(
        self, name: str, *, filename: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseProfileFile:
        """
        Parameters
        ----------
        name : str

        filename : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseProfileFile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.add_file(
            name="name",
            filename="filename",
            request="string",
        )
        """
        _response = self._raw_client.add_file(name, filename=filename, request=request, request_options=request_options)
        return _response.data

    def update_directories(
        self, name: str, directories: typing.Sequence[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        directories : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.update_directories(
            name="name",
            directories="directories",
        )
        """
        _response = self._raw_client.update_directories(name, directories, request_options=request_options)
        return _response.data

    def send_profile(
        self, name: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.send_profile(
            name="name",
            request=["string"],
        )
        """
        _response = self._raw_client.send_profile(name, request=request, request_options=request_options)
        return _response.data

    def get_all_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_all_profile()
        """
        _response = self._raw_client.get_all_profile(request_options=request_options)
        return _response.data

    def get_files(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListProfileFile:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfileFile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_files(
            name="name",
        )
        """
        _response = self._raw_client.get_files(name, request_options=request_options)
        return _response.data

    def get_file2(self, name: str, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_file2(
            name="name",
            id=1000000,
        )
        """
        _response = self._raw_client.get_file2(name, id, request_options=request_options)
        return _response.data

    def delete_file1(self, name: str, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.delete_file1(
            name="name",
            id=1000000,
        )
        """
        _response = self._raw_client.delete_file1(name, id, request_options=request_options)
        return _response.data

    def get_directories(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListProfileDirectory:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfileDirectory
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_directories(
            name="name",
        )
        """
        _response = self._raw_client.get_directories(name, request_options=request_options)
        return _response.data

    def delete_directories(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.delete_directories(
            name="name",
        )
        """
        _response = self._raw_client.delete_directories(name, request_options=request_options)
        return _response.data

    def get_valid_directories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.get_valid_directories()
        """
        _response = self._raw_client.get_valid_directories(request_options=request_options)
        return _response.data

    def delete_profile(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.profile_admin_api.delete_profile(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_profile(id, request_options=request_options)
        return _response.data


class AsyncProfileAdminApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileAdminApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileAdminApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileAdminApiClient
        """
        return self._raw_client

    async def get_profile(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseProfile:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseProfile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_profile(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_profile(name, request_options=request_options)
        return _response.data

    async def create_profile(
        self,
        name: str,
        *,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.create_profile(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_profile(name, group=group, request_options=request_options)
        return _response.data

    async def update_profile(
        self,
        name_: str,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        apply_on_enrollment: typing.Optional[bool] = OMIT,
        apply_on_connect: typing.Optional[bool] = OMIT,
        type: typing.Optional[str] = OMIT,
        updated: typing.Optional[dt.datetime] = OMIT,
        tool: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name_ : str

        id : typing.Optional[int]

        name : typing.Optional[str]

        active : typing.Optional[bool]

        apply_on_enrollment : typing.Optional[bool]

        apply_on_connect : typing.Optional[bool]

        type : typing.Optional[str]

        updated : typing.Optional[dt.datetime]

        tool : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.update_profile(
                name_="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_profile(
            name_,
            id=id,
            name=name,
            active=active,
            apply_on_enrollment=apply_on_enrollment,
            apply_on_connect=apply_on_connect,
            type=type,
            updated=updated,
            tool=tool,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    async def add_file(
        self, name: str, *, filename: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseProfileFile:
        """
        Parameters
        ----------
        name : str

        filename : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseProfileFile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.add_file(
                name="name",
                filename="filename",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_file(
            name, filename=filename, request=request, request_options=request_options
        )
        return _response.data

    async def update_directories(
        self, name: str, directories: typing.Sequence[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        directories : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.update_directories(
                name="name",
                directories="directories",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_directories(name, directories, request_options=request_options)
        return _response.data

    async def send_profile(
        self, name: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.send_profile(
                name="name",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_profile(name, request=request, request_options=request_options)
        return _response.data

    async def get_all_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_all_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_profile(request_options=request_options)
        return _response.data

    async def get_files(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListProfileFile:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfileFile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_files(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_files(name, request_options=request_options)
        return _response.data

    async def get_file2(self, name: str, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_file2(
                name="name",
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file2(name, id, request_options=request_options)
        return _response.data

    async def delete_file1(self, name: str, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.delete_file1(
                name="name",
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file1(name, id, request_options=request_options)
        return _response.data

    async def get_directories(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListProfileDirectory:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListProfileDirectory
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_directories(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_directories(name, request_options=request_options)
        return _response.data

    async def delete_directories(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.delete_directories(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_directories(name, request_options=request_options)
        return _response.data

    async def get_valid_directories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.get_valid_directories()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_valid_directories(request_options=request_options)
        return _response.data

    async def delete_profile(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.profile_admin_api.delete_profile(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_profile(id, request_options=request_options)
        return _response.data
