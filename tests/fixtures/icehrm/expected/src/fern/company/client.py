

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCompanyClient, RawCompanyClient
from .types.get_company_structures_id_details_response import GetCompanyStructuresIdDetailsResponse


class CompanyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompanyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompanyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompanyClient
        """
        return self._raw_client

    def get_company_structure_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCompanyStructuresIdDetailsResponse:
        """
        Get company structure with children and employees

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCompanyStructuresIdDetailsResponse
            Company structure details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company.get_company_structure_details(
            id=1,
        )
        """
        _response = self._raw_client.get_company_structure_details(id, request_options=request_options)
        return _response.data

    def get_upcoming_approved_leaves(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.company.get_upcoming_approved_leaves()
        """
        _response = self._raw_client.get_upcoming_approved_leaves(request_options=request_options)
        return _response.data

    def get_company_structure_tree(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.company.get_company_structure_tree()
        """
        _response = self._raw_client.get_company_structure_tree(request_options=request_options)
        return _response.data

    def get_manager_hierarchy(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.company.get_manager_hierarchy()
        """
        _response = self._raw_client.get_manager_hierarchy(request_options=request_options)
        return _response.data

    def get_top_attendance(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.company.get_top_attendance()
        """
        _response = self._raw_client.get_top_attendance(request_options=request_options)
        return _response.data


class AsyncCompanyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompanyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompanyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompanyClient
        """
        return self._raw_client

    async def get_company_structure_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCompanyStructuresIdDetailsResponse:
        """
        Get company structure with children and employees

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCompanyStructuresIdDetailsResponse
            Company structure details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company.get_company_structure_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_company_structure_details(id, request_options=request_options)
        return _response.data

    async def get_upcoming_approved_leaves(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.company.get_upcoming_approved_leaves()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_upcoming_approved_leaves(request_options=request_options)
        return _response.data

    async def get_company_structure_tree(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.company.get_company_structure_tree()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_company_structure_tree(request_options=request_options)
        return _response.data

    async def get_manager_hierarchy(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.company.get_manager_hierarchy()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_manager_hierarchy(request_options=request_options)
        return _response.data

    async def get_top_attendance(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.company.get_top_attendance()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_top_attendance(request_options=request_options)
        return _response.data
