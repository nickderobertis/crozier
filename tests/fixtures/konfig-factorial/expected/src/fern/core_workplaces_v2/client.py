

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workplace import Workplace
from .raw_client import AsyncRawCoreWorkplacesV2Client, RawCoreWorkplacesV2Client


OMIT = typing.cast(typing.Any, ...)


class CoreWorkplacesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreWorkplacesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreWorkplacesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreWorkplacesV2Client
        """
        return self._raw_client

    def get_all_workplaces(
        self,
        *,
        ids: typing.Optional[str] = None,
        employee_ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Workplace]:
        """
        This endpoint allows you to retrieve all workplaces for a company

        Parameters
        ----------
        ids : typing.Optional[str]
            Workplaces id comma separated values

        employee_ids : typing.Optional[str]
            Employees id comma separated values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workplace]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_workplaces_v2.get_all_workplaces(
            ids="1,2",
            employee_ids="1,2",
        )
        """
        _response = self._raw_client.get_all_workplaces(
            ids=ids, employee_ids=employee_ids, request_options=request_options
        )
        return _response.data

    def create_a_workplace(
        self,
        *,
        name: str,
        country: str,
        timezone: str,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workplace:
        """
        Creates a workplace for a company

        Parameters
        ----------
        name : str

        country : str

        timezone : str

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        company_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        main : typing.Optional[bool]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_workplaces_v2.create_a_workplace(
            name="First Workspace",
            country="es",
            timezone="etc/UTC",
        )
        """
        _response = self._raw_client.create_a_workplace(
            name=name,
            country=country,
            timezone=timezone,
            state=state,
            city=city,
            address_line1=address_line1,
            address_line2=address_line2,
            postal_code=postal_code,
            phone_number=phone_number,
            company_id=company_id,
            legal_entity_id=legal_entity_id,
            main=main,
            latitude=latitude,
            longitude=longitude,
            request_options=request_options,
        )
        return _response.data

    def get_a_workplace(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Workplace:
        """
        This endpoint allows you to retrieve a workplace by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_workplaces_v2.get_a_workplace(
            id=1,
        )
        """
        _response = self._raw_client.get_a_workplace(id, request_options=request_options)
        return _response.data

    def updates_a_workplace(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workplace:
        """
        Updates a workplace of a company

        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        country : typing.Optional[str]

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        payroll_policy_id : typing.Optional[int]

        main : typing.Optional[bool]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_workplaces_v2.updates_a_workplace(
            id=1,
        )
        """
        _response = self._raw_client.updates_a_workplace(
            id,
            name=name,
            country=country,
            state=state,
            city=city,
            address_line1=address_line1,
            address_line2=address_line2,
            postal_code=postal_code,
            phone_number=phone_number,
            payroll_policy_id=payroll_policy_id,
            main=main,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    def delete_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Workplace]:
        """
        Delete a workplace

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workplace]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_workplaces_v2.delete_a_workplace(
            id=1,
        )
        """
        _response = self._raw_client.delete_a_workplace(id, request_options=request_options)
        return _response.data


class AsyncCoreWorkplacesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreWorkplacesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreWorkplacesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreWorkplacesV2Client
        """
        return self._raw_client

    async def get_all_workplaces(
        self,
        *,
        ids: typing.Optional[str] = None,
        employee_ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Workplace]:
        """
        This endpoint allows you to retrieve all workplaces for a company

        Parameters
        ----------
        ids : typing.Optional[str]
            Workplaces id comma separated values

        employee_ids : typing.Optional[str]
            Employees id comma separated values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workplace]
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
            await client.core_workplaces_v2.get_all_workplaces(
                ids="1,2",
                employee_ids="1,2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_workplaces(
            ids=ids, employee_ids=employee_ids, request_options=request_options
        )
        return _response.data

    async def create_a_workplace(
        self,
        *,
        name: str,
        country: str,
        timezone: str,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workplace:
        """
        Creates a workplace for a company

        Parameters
        ----------
        name : str

        country : str

        timezone : str

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        company_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        main : typing.Optional[bool]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_workplaces_v2.create_a_workplace(
                name="First Workspace",
                country="es",
                timezone="etc/UTC",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_workplace(
            name=name,
            country=country,
            timezone=timezone,
            state=state,
            city=city,
            address_line1=address_line1,
            address_line2=address_line2,
            postal_code=postal_code,
            phone_number=phone_number,
            company_id=company_id,
            legal_entity_id=legal_entity_id,
            main=main,
            latitude=latitude,
            longitude=longitude,
            request_options=request_options,
        )
        return _response.data

    async def get_a_workplace(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Workplace:
        """
        This endpoint allows you to retrieve a workplace by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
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
            await client.core_workplaces_v2.get_a_workplace(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_workplace(id, request_options=request_options)
        return _response.data

    async def updates_a_workplace(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workplace:
        """
        Updates a workplace of a company

        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        country : typing.Optional[str]

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        payroll_policy_id : typing.Optional[int]

        main : typing.Optional[bool]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workplace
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
            await client.core_workplaces_v2.updates_a_workplace(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updates_a_workplace(
            id,
            name=name,
            country=country,
            state=state,
            city=city,
            address_line1=address_line1,
            address_line2=address_line2,
            postal_code=postal_code,
            phone_number=phone_number,
            payroll_policy_id=payroll_policy_id,
            main=main,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Workplace]:
        """
        Delete a workplace

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Workplace]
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
            await client.core_workplaces_v2.delete_a_workplace(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_workplace(id, request_options=request_options)
        return _response.data
