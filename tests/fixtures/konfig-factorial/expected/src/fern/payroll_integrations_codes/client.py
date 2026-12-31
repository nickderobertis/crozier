

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.code import Code
from ..types.employee_v2 import EmployeeV2
from .raw_client import AsyncRawPayrollIntegrationsCodesClient, RawPayrollIntegrationsCodesClient
from .types.get_v2payroll_integrations_codes_id_find_employee_request_integration import (
    GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration,
)
from .types.get_v2payroll_integrations_codes_request_integration import GetV2PayrollIntegrationsCodesRequestIntegration
from .types.post_v2payroll_integrations_codes_request_codeable_type import (
    PostV2PayrollIntegrationsCodesRequestCodeableType,
)
from .types.post_v2payroll_integrations_codes_request_integration import (
    PostV2PayrollIntegrationsCodesRequestIntegration,
)


OMIT = typing.cast(typing.Any, ...)


class PayrollIntegrationsCodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollIntegrationsCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollIntegrationsCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollIntegrationsCodesClient
        """
        return self._raw_client

    def get_all_codes_for_a_specific_integration(
        self,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration] = None,
        code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Code]:
        """
        This endpoint allows fetching all available Codes, scoped to the integration name

        Parameters
        ----------
        integration : typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration]
            Payroll Integration name

        code : typing.Optional[str]
            Unique identifier to relate Factorial with different payroll softwares

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Code]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_integrations_codes.get_all_codes_for_a_specific_integration(
            code="TEST_CODE",
        )
        """
        _response = self._raw_client.get_all_codes_for_a_specific_integration(
            integration=integration, code=code, request_options=request_options
        )
        return _response.data

    def create_a_payroll_integration_code(
        self,
        *,
        code: str,
        codeable_id: int,
        codeable_type: PostV2PayrollIntegrationsCodesRequestCodeableType,
        integration: PostV2PayrollIntegrationsCodesRequestIntegration,
        forfait_jours: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Code:
        """
        This endpoint allows you create and store Payroll Integrations Codes in Factorial.

        Parameters
        ----------
        code : str

        codeable_id : int

        codeable_type : PostV2PayrollIntegrationsCodesRequestCodeableType

        integration : PostV2PayrollIntegrationsCodesRequestIntegration

        forfait_jours : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
            Created

        Examples
        --------
        from fern.payroll_integrations_codes import (
            PostV2PayrollIntegrationsCodesRequestCodeableType,
            PostV2PayrollIntegrationsCodesRequestIntegration,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_integrations_codes.create_a_payroll_integration_code(
            code="TEST_CODE",
            codeable_id=12,
            codeable_type=PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY,
            integration=PostV2PayrollIntegrationsCodesRequestIntegration.A3INNUVA,
        )
        """
        _response = self._raw_client.create_a_payroll_integration_code(
            code=code,
            codeable_id=codeable_id,
            codeable_type=codeable_type,
            integration=integration,
            forfait_jours=forfait_jours,
            request_options=request_options,
        )
        return _response.data

    def delete_a_payroll_integration_code(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Code:
        """
        Deletes an existing payroll code

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_integrations_codes.delete_a_payroll_integration_code(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_payroll_integration_code(id, request_options=request_options)
        return _response.data

    def update_a_payroll_integration_code(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Code:
        """
        Update a Payroll Integration Code

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : typing.Optional[int]

        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_integrations_codes.update_a_payroll_integration_code(
            id_path_param="id",
        )
        """
        _response = self._raw_client.update_a_payroll_integration_code(
            id_path_param, id=id, code=code, request_options=request_options
        )
        return _response.data

    def find_employee_assigned_to_a_payroll_integration_code(
        self,
        id: str,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EmployeeV2]:
        """
        This endpoint allows fetching an Employee through a Payroll Integration Code

        Parameters
        ----------
        id : str
            (Required)

        integration : typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration]
            Payroll Integration name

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
        client.payroll_integrations_codes.find_employee_assigned_to_a_payroll_integration_code(
            id="id",
        )
        """
        _response = self._raw_client.find_employee_assigned_to_a_payroll_integration_code(
            id, integration=integration, request_options=request_options
        )
        return _response.data


class AsyncPayrollIntegrationsCodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollIntegrationsCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollIntegrationsCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollIntegrationsCodesClient
        """
        return self._raw_client

    async def get_all_codes_for_a_specific_integration(
        self,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration] = None,
        code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Code]:
        """
        This endpoint allows fetching all available Codes, scoped to the integration name

        Parameters
        ----------
        integration : typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration]
            Payroll Integration name

        code : typing.Optional[str]
            Unique identifier to relate Factorial with different payroll softwares

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Code]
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
            await client.payroll_integrations_codes.get_all_codes_for_a_specific_integration(
                code="TEST_CODE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_codes_for_a_specific_integration(
            integration=integration, code=code, request_options=request_options
        )
        return _response.data

    async def create_a_payroll_integration_code(
        self,
        *,
        code: str,
        codeable_id: int,
        codeable_type: PostV2PayrollIntegrationsCodesRequestCodeableType,
        integration: PostV2PayrollIntegrationsCodesRequestIntegration,
        forfait_jours: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Code:
        """
        This endpoint allows you create and store Payroll Integrations Codes in Factorial.

        Parameters
        ----------
        code : str

        codeable_id : int

        codeable_type : PostV2PayrollIntegrationsCodesRequestCodeableType

        integration : PostV2PayrollIntegrationsCodesRequestIntegration

        forfait_jours : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
            Created

        Examples
        --------
        import asyncio

        from fern.payroll_integrations_codes import (
            PostV2PayrollIntegrationsCodesRequestCodeableType,
            PostV2PayrollIntegrationsCodesRequestIntegration,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll_integrations_codes.create_a_payroll_integration_code(
                code="TEST_CODE",
                codeable_id=12,
                codeable_type=PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY,
                integration=PostV2PayrollIntegrationsCodesRequestIntegration.A3INNUVA,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_payroll_integration_code(
            code=code,
            codeable_id=codeable_id,
            codeable_type=codeable_type,
            integration=integration,
            forfait_jours=forfait_jours,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_payroll_integration_code(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Code:
        """
        Deletes an existing payroll code

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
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
            await client.payroll_integrations_codes.delete_a_payroll_integration_code(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_payroll_integration_code(id, request_options=request_options)
        return _response.data

    async def update_a_payroll_integration_code(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Code:
        """
        Update a Payroll Integration Code

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : typing.Optional[int]

        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Code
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
            await client.payroll_integrations_codes.update_a_payroll_integration_code(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_payroll_integration_code(
            id_path_param, id=id, code=code, request_options=request_options
        )
        return _response.data

    async def find_employee_assigned_to_a_payroll_integration_code(
        self,
        id: str,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EmployeeV2]:
        """
        This endpoint allows fetching an Employee through a Payroll Integration Code

        Parameters
        ----------
        id : str
            (Required)

        integration : typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration]
            Payroll Integration name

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
            await client.payroll_integrations_codes.find_employee_assigned_to_a_payroll_integration_code(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_employee_assigned_to_a_payroll_integration_code(
            id, integration=integration, request_options=request_options
        )
        return _response.data
