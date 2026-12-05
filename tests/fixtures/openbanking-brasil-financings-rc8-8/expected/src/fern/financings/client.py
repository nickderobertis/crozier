

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.response_financings_contract import ResponseFinancingsContract
from ..types.response_financings_contract_list import ResponseFinancingsContractList
from ..types.response_financings_instalments import ResponseFinancingsInstalments
from ..types.response_financings_payments import ResponseFinancingsPayments
from ..types.response_financings_warranties import ResponseFinancingsWarranties
from .raw_client import AsyncRawFinancingsClient, RawFinancingsClient


class FinancingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancingsClient
        """
        return self._raw_client

    def get_contracts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsContractList:
        """
        Método para obter a lista de contratos de empréstimo mantidos pelo cliente na instituição transmissora e para os quais ele tenha fornecido consentimento

        Parameters
        ----------
        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsContractList
            Lista de contratos obtida com sucesso.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )
        client.financings.get_contracts()
        """
        _response = self._raw_client.get_contracts(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    def get_contracts_contract_id(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseFinancingsContract:
        """
        Método para obter os dados do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsContract
            Dados do contrato de financiamento identificado por contractId

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )
        client.financings.get_contracts_contract_id(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.get_contracts_contract_id(contract_id, request_options=request_options)
        return _response.data

    def get_contracts_contract_id_warranties(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsWarranties:
        """
        Método para obter a lista de garantias vinculadas ao contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsWarranties
            Lista de garantias vinculadas ao contrato de financiamento identificado por contractId

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )
        client.financings.get_contracts_contract_id_warranties(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.get_contracts_contract_id_warranties(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def get_contracts_contract_id_scheduled_instalments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsInstalments:
        """
        Método para obter os dados do cronograma de parcelas do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsInstalments
            Dados do cronograma de parcelas do contrato de financiamento identificado por contractId

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )
        client.financings.get_contracts_contract_id_scheduled_instalments(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.get_contracts_contract_id_scheduled_instalments(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def get_contracts_contract_id_payments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsPayments:
        """
        Método para obter os dados de pagamentos do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsPayments
            Dados de pagamentos do contrato de financiamento identificado por contractId

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )
        client.financings.get_contracts_contract_id_payments(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.get_contracts_contract_id_payments(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data


class AsyncFinancingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancingsClient
        """
        return self._raw_client

    async def get_contracts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsContractList:
        """
        Método para obter a lista de contratos de empréstimo mantidos pelo cliente na instituição transmissora e para os quais ele tenha fornecido consentimento

        Parameters
        ----------
        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsContractList
            Lista de contratos obtida com sucesso.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.financings.get_contracts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contracts(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get_contracts_contract_id(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseFinancingsContract:
        """
        Método para obter os dados do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsContract
            Dados do contrato de financiamento identificado por contractId

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.financings.get_contracts_contract_id(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contracts_contract_id(contract_id, request_options=request_options)
        return _response.data

    async def get_contracts_contract_id_warranties(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsWarranties:
        """
        Método para obter a lista de garantias vinculadas ao contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsWarranties
            Lista de garantias vinculadas ao contrato de financiamento identificado por contractId

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.financings.get_contracts_contract_id_warranties(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contracts_contract_id_warranties(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get_contracts_contract_id_scheduled_instalments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsInstalments:
        """
        Método para obter os dados do cronograma de parcelas do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsInstalments
            Dados do cronograma de parcelas do contrato de financiamento identificado por contractId

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.financings.get_contracts_contract_id_scheduled_instalments(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contracts_contract_id_scheduled_instalments(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get_contracts_contract_id_payments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseFinancingsPayments:
        """
        Método para obter os dados de pagamentos do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseFinancingsPayments
            Dados de pagamentos do contrato de financiamento identificado por contractId

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            fapi_auth_date="YOUR_FAPI_AUTH_DATE",
            fapi_customer_ip_address="YOUR_FAPI_CUSTOMER_IP_ADDRESS",
            fapi_interaction_id="YOUR_FAPI_INTERACTION_ID",
            customer_user_agent="YOUR_CUSTOMER_USER_AGENT",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.financings.get_contracts_contract_id_payments(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contracts_contract_id_payments(
            contract_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data
