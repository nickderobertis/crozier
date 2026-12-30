

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCompanyAssetsClient, RawCompanyAssetsClient


OMIT = typing.cast(typing.Any, ...)


class CompanyAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompanyAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompanyAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompanyAssetsClient
        """
        return self._raw_client

    def get_asset_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_asset_types()
        """
        _response = self._raw_client.get_asset_types(request_options=request_options)
        return _response.data

    def create_update_asset_type(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.create_update_asset_type()
        """
        _response = self._raw_client.create_update_asset_type(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    def get_asset_type(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_asset_type(
            id=1,
        )
        """
        _response = self._raw_client.get_asset_type(id, request_options=request_options)
        return _response.data

    def delete_asset_type(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.delete_asset_type(
            id=1,
        )
        """
        _response = self._raw_client.delete_asset_type(id, request_options=request_options)
        return _response.data

    def get_company_assets(
        self,
        *,
        search: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        type: typing.Optional[int] = None,
        employee: typing.Optional[int] = None,
        department: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        status : typing.Optional[str]

        type : typing.Optional[int]

        employee : typing.Optional[int]

        department : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_company_assets()
        """
        _response = self._raw_client.get_company_assets(
            search=search,
            status=status,
            type=type,
            employee=employee,
            department=department,
            request_options=request_options,
        )
        return _response.data

    def create_update_asset(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.create_update_asset(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_asset(request=request, request_options=request_options)
        return _response.data

    def get_asset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_asset(
            id=1,
        )
        """
        _response = self._raw_client.get_asset(id, request_options=request_options)
        return _response.data

    def delete_asset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.delete_asset(
            id=1,
        )
        """
        _response = self._raw_client.delete_asset(id, request_options=request_options)
        return _response.data

    def get_employees_for_asset_assignment(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_employees_for_asset_assignment()
        """
        _response = self._raw_client.get_employees_for_asset_assignment(request_options=request_options)
        return _response.data

    def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_departments()
        """
        _response = self._raw_client.get_departments(request_options=request_options)
        return _response.data

    def get_asset_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company_assets.get_asset_statistics()
        """
        _response = self._raw_client.get_asset_statistics(request_options=request_options)
        return _response.data


class AsyncCompanyAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompanyAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompanyAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompanyAssetsClient
        """
        return self._raw_client

    async def get_asset_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_asset_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_types(request_options=request_options)
        return _response.data

    async def create_update_asset_type(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.create_update_asset_type()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_asset_type(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_asset_type(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_asset_type(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_type(id, request_options=request_options)
        return _response.data

    async def delete_asset_type(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.delete_asset_type(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset_type(id, request_options=request_options)
        return _response.data

    async def get_company_assets(
        self,
        *,
        search: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        type: typing.Optional[int] = None,
        employee: typing.Optional[int] = None,
        department: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        status : typing.Optional[str]

        type : typing.Optional[int]

        employee : typing.Optional[int]

        department : typing.Optional[int]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_company_assets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_company_assets(
            search=search,
            status=status,
            type=type,
            employee=employee,
            department=department,
            request_options=request_options,
        )
        return _response.data

    async def create_update_asset(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.create_update_asset(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_asset(request=request, request_options=request_options)
        return _response.data

    async def get_asset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_asset(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset(id, request_options=request_options)
        return _response.data

    async def delete_asset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.delete_asset(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset(id, request_options=request_options)
        return _response.data

    async def get_employees_for_asset_assignment(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_employees_for_asset_assignment()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employees_for_asset_assignment(request_options=request_options)
        return _response.data

    async def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_departments()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_departments(request_options=request_options)
        return _response.data

    async def get_asset_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company_assets.get_asset_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_statistics(request_options=request_options)
        return _response.data
