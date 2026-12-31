

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.employee import Employee
from .raw_client import AsyncRawCoreEmployeesV1Client, RawCoreEmployeesV1Client
from .types.post_v1employees_request_role import PostV1EmployeesRequestRole
from .types.put_v1employees_id_request_role import PutV1EmployeesIdRequestRole


OMIT = typing.cast(typing.Any, ...)


class CoreEmployeesV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreEmployeesV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreEmployeesV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreEmployeesV1Client
        """
        return self._raw_client

    def get_employees_from_a_company(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Employee]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Employee]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.get_employees_from_a_company()
        """
        _response = self._raw_client.get_employees_from_a_company(request_options=request_options)
        return _response.data

    def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        start_date: typing.Optional[str] = OMIT,
        regular_access_starts_on: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PostV1EmployeesRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        start_date : typing.Optional[str]

        regular_access_starts_on : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PostV1EmployeesRequestRole]

        timeoff_manager_id : typing.Optional[int]

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.create_employee(
            email="bob_stone@factorial.co",
            first_name="Bob",
            last_name="Stone",
        )
        """
        _response = self._raw_client.create_employee(
            email=email,
            first_name=first_name,
            last_name=last_name,
            birthday_on=birthday_on,
            start_date=start_date,
            regular_access_starts_on=regular_access_starts_on,
            manager_id=manager_id,
            role=role,
            timeoff_manager_id=timeoff_manager_id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            company_identifier=company_identifier,
            phone_number=phone_number,
            request_options=request_options,
        )
        return _response.data

    def get_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.get_employee(
            id="id",
        )
        """
        _response = self._raw_client.get_employee(id, request_options=request_options)
        return _response.data

    def update_employee(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PutV1EmployeesIdRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PutV1EmployeesIdRequestRole]

        timeoff_manager_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.update_employee(
            id="id",
        )
        """
        _response = self._raw_client.update_employee(
            id,
            first_name=first_name,
            last_name=last_name,
            manager_id=manager_id,
            role=role,
            timeoff_manager_id=timeoff_manager_id,
            company_identifier=company_identifier,
            request_options=request_options,
        )
        return _response.data

    def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Terminate employee

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.terminate_employee(
            id="id",
        )
        """
        _response = self._raw_client.terminate_employee(
            id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            termination_assigned_manager_id=termination_assigned_manager_id,
            request_options=request_options,
        )
        return _response.data

    def unterminate_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Unterminate employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v1.unterminate_employee(
            id="id",
        )
        """
        _response = self._raw_client.unterminate_employee(id, request_options=request_options)
        return _response.data


class AsyncCoreEmployeesV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreEmployeesV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreEmployeesV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreEmployeesV1Client
        """
        return self._raw_client

    async def get_employees_from_a_company(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Employee]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Employee]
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
            await client.core_employees_v1.get_employees_from_a_company()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employees_from_a_company(request_options=request_options)
        return _response.data

    async def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        start_date: typing.Optional[str] = OMIT,
        regular_access_starts_on: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PostV1EmployeesRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        start_date : typing.Optional[str]

        regular_access_starts_on : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PostV1EmployeesRequestRole]

        timeoff_manager_id : typing.Optional[int]

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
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
            await client.core_employees_v1.create_employee(
                email="bob_stone@factorial.co",
                first_name="Bob",
                last_name="Stone",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_employee(
            email=email,
            first_name=first_name,
            last_name=last_name,
            birthday_on=birthday_on,
            start_date=start_date,
            regular_access_starts_on=regular_access_starts_on,
            manager_id=manager_id,
            role=role,
            timeoff_manager_id=timeoff_manager_id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            company_identifier=company_identifier,
            phone_number=phone_number,
            request_options=request_options,
        )
        return _response.data

    async def get_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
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
            await client.core_employees_v1.get_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee(id, request_options=request_options)
        return _response.data

    async def update_employee(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PutV1EmployeesIdRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PutV1EmployeesIdRequestRole]

        timeoff_manager_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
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
            await client.core_employees_v1.update_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_employee(
            id,
            first_name=first_name,
            last_name=last_name,
            manager_id=manager_id,
            role=role,
            timeoff_manager_id=timeoff_manager_id,
            company_identifier=company_identifier,
            request_options=request_options,
        )
        return _response.data

    async def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Employee:
        """
        Terminate employee

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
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
            await client.core_employees_v1.terminate_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.terminate_employee(
            id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            termination_assigned_manager_id=termination_assigned_manager_id,
            request_options=request_options,
        )
        return _response.data

    async def unterminate_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Employee:
        """
        Unterminate employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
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
            await client.core_employees_v1.unterminate_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unterminate_employee(id, request_options=request_options)
        return _response.data
