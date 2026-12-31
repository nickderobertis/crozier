

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.employee_v2 import EmployeeV2
from .raw_client import AsyncRawCoreEmployeesV2Client, RawCoreEmployeesV2Client
from .types.post_v2core_employees_id_terminate_request_termination_reason_type import (
    PostV2CoreEmployeesIdTerminateRequestTerminationReasonType,
)
from .types.post_v2core_employees_request_gender import PostV2CoreEmployeesRequestGender
from .types.post_v2core_employees_request_identifier_type import PostV2CoreEmployeesRequestIdentifierType
from .types.post_v2core_employees_request_role import PostV2CoreEmployeesRequestRole
from .types.put_v2core_employees_id_request_gender import PutV2CoreEmployeesIdRequestGender
from .types.put_v2core_employees_id_request_identifier_type import PutV2CoreEmployeesIdRequestIdentifierType
from .types.put_v2core_employees_id_request_role import PutV2CoreEmployeesIdRequestRole


OMIT = typing.cast(typing.Any, ...)


class CoreEmployeesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreEmployeesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreEmployeesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreEmployeesV2Client
        """
        return self._raw_client

    def get_employees_from_a_company(
        self, *, full_text_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EmployeeV2]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        full_text_name : typing.Optional[str]
            Retrieves the list of employees by full names

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.get_employees_from_a_company(
            full_text_name="Bob Stone",
        )
        """
        _response = self._raw_client.get_employees_from_a_company(
            full_text_name=full_text_name, request_options=request_options
        )
        return _response.data

    def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PostV2CoreEmployeesRequestRole] = OMIT,
        gender: typing.Optional[PostV2CoreEmployeesRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PostV2CoreEmployeesRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        role : typing.Optional[PostV2CoreEmployeesRequestRole]

        gender : typing.Optional[PostV2CoreEmployeesRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PostV2CoreEmployeesRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        company_id : typing.Optional[int]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.create_employee(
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
            role=role,
            gender=gender,
            identifier=identifier,
            identifier_type=identifier_type,
            nationality=nationality,
            bank_number=bank_number,
            country=country,
            city=city,
            state=state,
            postal_code=postal_code,
            address_line1=address_line1,
            address_line2=address_line2,
            swift_bic=swift_bic,
            company_id=company_id,
            manager_id=manager_id,
            location_id=location_id,
            timeoff_manager_id=timeoff_manager_id,
            legal_entity_id=legal_entity_id,
            company_identifier=company_identifier,
            phone_number=phone_number,
            social_security_number=social_security_number,
            tax_id=tax_id,
            request_options=request_options,
        )
        return _response.data

    def get_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EmployeeV2:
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
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.get_employee(
            id="id",
        )
        """
        _response = self._raw_client.get_employee(id, request_options=request_options)
        return _response.data

    def update_employee(
        self,
        id: str,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PutV2CoreEmployeesIdRequestRole] = OMIT,
        gender: typing.Optional[PutV2CoreEmployeesIdRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        contact_name: typing.Optional[str] = OMIT,
        contact_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        email : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        birthday_on : typing.Optional[str]

        role : typing.Optional[PutV2CoreEmployeesIdRequestRole]

        gender : typing.Optional[PutV2CoreEmployeesIdRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        contact_name : typing.Optional[str]

        contact_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.update_employee(
            id="id",
        )
        """
        _response = self._raw_client.update_employee(
            id,
            email=email,
            first_name=first_name,
            last_name=last_name,
            birthday_on=birthday_on,
            role=role,
            gender=gender,
            identifier=identifier,
            identifier_type=identifier_type,
            nationality=nationality,
            bank_number=bank_number,
            country=country,
            city=city,
            state=state,
            postal_code=postal_code,
            address_line1=address_line1,
            address_line2=address_line2,
            swift_bic=swift_bic,
            manager_id=manager_id,
            location_id=location_id,
            timeoff_manager_id=timeoff_manager_id,
            phone_number=phone_number,
            social_security_number=social_security_number,
            legal_entity_id=legal_entity_id,
            company_identifier=company_identifier,
            contact_name=contact_name,
            contact_number=contact_number,
            tax_id=tax_id,
            request_options=request_options,
        )
        return _response.data

    def invite_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EmployeeV2:
        """
        When inviting an employee an email is sent to their email. You can resend the email as long as the employee has not accepted the invitation yet.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.invite_employee(
            id="id",
        )
        """
        _response = self._raw_client.invite_employee(id, request_options=request_options)
        return _response.data

    def change_employee_email(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EmployeeV2:
        """
        Changes the email only if the employee has not been confirmed and it does not exist another employee with the requested email.

        Parameters
        ----------
        id : str
            (Required)

        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.change_employee_email(
            id="id",
            email="bob_stone1@factorial.co",
        )
        """
        _response = self._raw_client.change_employee_email(id, email=email, request_options=request_options)
        return _response.data

    def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: str,
        termination_reason: typing.Optional[str] = OMIT,
        termination_reason_type: typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Set the termination date and other termination related parameters for an employee. The employee will finally terminate on the date provided.

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : str

        termination_reason : typing.Optional[str]

        termination_reason_type : typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.terminate_employee(
            id="id",
            terminated_on="2023-02-08",
        )
        """
        _response = self._raw_client.terminate_employee(
            id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            termination_reason_type=termination_reason_type,
            termination_assigned_manager_id=termination_assigned_manager_id,
            request_options=request_options,
        )
        return _response.data

    def unterminate_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EmployeeV2:
        """
        Unterminate the employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_employees_v2.unterminate_employee(
            id="id",
        )
        """
        _response = self._raw_client.unterminate_employee(id, request_options=request_options)
        return _response.data


class AsyncCoreEmployeesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreEmployeesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreEmployeesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreEmployeesV2Client
        """
        return self._raw_client

    async def get_employees_from_a_company(
        self, *, full_text_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EmployeeV2]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        full_text_name : typing.Optional[str]
            Retrieves the list of employees by full names

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeV2]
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
            await client.core_employees_v2.get_employees_from_a_company(
                full_text_name="Bob Stone",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employees_from_a_company(
            full_text_name=full_text_name, request_options=request_options
        )
        return _response.data

    async def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PostV2CoreEmployeesRequestRole] = OMIT,
        gender: typing.Optional[PostV2CoreEmployeesRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PostV2CoreEmployeesRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        role : typing.Optional[PostV2CoreEmployeesRequestRole]

        gender : typing.Optional[PostV2CoreEmployeesRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PostV2CoreEmployeesRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        company_id : typing.Optional[int]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.create_employee(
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
            role=role,
            gender=gender,
            identifier=identifier,
            identifier_type=identifier_type,
            nationality=nationality,
            bank_number=bank_number,
            country=country,
            city=city,
            state=state,
            postal_code=postal_code,
            address_line1=address_line1,
            address_line2=address_line2,
            swift_bic=swift_bic,
            company_id=company_id,
            manager_id=manager_id,
            location_id=location_id,
            timeoff_manager_id=timeoff_manager_id,
            legal_entity_id=legal_entity_id,
            company_identifier=company_identifier,
            phone_number=phone_number,
            social_security_number=social_security_number,
            tax_id=tax_id,
            request_options=request_options,
        )
        return _response.data

    async def get_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EmployeeV2:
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
        EmployeeV2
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
            await client.core_employees_v2.get_employee(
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
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PutV2CoreEmployeesIdRequestRole] = OMIT,
        gender: typing.Optional[PutV2CoreEmployeesIdRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        contact_name: typing.Optional[str] = OMIT,
        contact_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        email : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        birthday_on : typing.Optional[str]

        role : typing.Optional[PutV2CoreEmployeesIdRequestRole]

        gender : typing.Optional[PutV2CoreEmployeesIdRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        contact_name : typing.Optional[str]

        contact_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.update_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_employee(
            id,
            email=email,
            first_name=first_name,
            last_name=last_name,
            birthday_on=birthday_on,
            role=role,
            gender=gender,
            identifier=identifier,
            identifier_type=identifier_type,
            nationality=nationality,
            bank_number=bank_number,
            country=country,
            city=city,
            state=state,
            postal_code=postal_code,
            address_line1=address_line1,
            address_line2=address_line2,
            swift_bic=swift_bic,
            manager_id=manager_id,
            location_id=location_id,
            timeoff_manager_id=timeoff_manager_id,
            phone_number=phone_number,
            social_security_number=social_security_number,
            legal_entity_id=legal_entity_id,
            company_identifier=company_identifier,
            contact_name=contact_name,
            contact_number=contact_number,
            tax_id=tax_id,
            request_options=request_options,
        )
        return _response.data

    async def invite_employee(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EmployeeV2:
        """
        When inviting an employee an email is sent to their email. You can resend the email as long as the employee has not accepted the invitation yet.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.invite_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite_employee(id, request_options=request_options)
        return _response.data

    async def change_employee_email(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EmployeeV2:
        """
        Changes the email only if the employee has not been confirmed and it does not exist another employee with the requested email.

        Parameters
        ----------
        id : str
            (Required)

        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.change_employee_email(
                id="id",
                email="bob_stone1@factorial.co",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_employee_email(id, email=email, request_options=request_options)
        return _response.data

    async def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: str,
        termination_reason: typing.Optional[str] = OMIT,
        termination_reason_type: typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeV2:
        """
        Set the termination date and other termination related parameters for an employee. The employee will finally terminate on the date provided.

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : str

        termination_reason : typing.Optional[str]

        termination_reason_type : typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.terminate_employee(
                id="id",
                terminated_on="2023-02-08",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.terminate_employee(
            id,
            terminated_on=terminated_on,
            termination_reason=termination_reason,
            termination_reason_type=termination_reason_type,
            termination_assigned_manager_id=termination_assigned_manager_id,
            request_options=request_options,
        )
        return _response.data

    async def unterminate_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmployeeV2:
        """
        Unterminate the employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeV2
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
            await client.core_employees_v2.unterminate_employee(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unterminate_employee(id, request_options=request_options)
        return _response.data
