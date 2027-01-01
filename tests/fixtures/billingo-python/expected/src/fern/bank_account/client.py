

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bank_account import BankAccount
from ..types.bank_account_list import BankAccountList
from ..types.currency import Currency
from .raw_client import AsyncRawBankAccountClient, RawBankAccountClient


OMIT = typing.cast(typing.Any, ...)


class BankAccountClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBankAccountClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBankAccountClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBankAccountClient
        """
        return self._raw_client

    def list_bank_account(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccountList:
        """
        Returns a list of your bank accounts. The bank accounts are returned sorted by creation date, with the most recent bank account appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccountList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.bank_account.list_bank_account()
        """
        _response = self._raw_client.list_bank_account(page=page, per_page=per_page, request_options=request_options)
        return _response.data

    def create_bank_account(
        self,
        *,
        name: str,
        account_number: str,
        currency: Currency,
        id: typing.Optional[int] = OMIT,
        account_number_iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        need_qr: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccount:
        """
        Create a new bank account. Returns a bank account object if the create is succeded.

        Parameters
        ----------
        name : str

        account_number : str

        currency : Currency

        id : typing.Optional[int]

        account_number_iban : typing.Optional[str]

        swift : typing.Optional[str]

        need_qr : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            BankAccount created successfully.

        Examples
        --------
        from fern import Currency, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.bank_account.create_bank_account(
            name="name",
            account_number="account_number",
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.create_bank_account(
            name=name,
            account_number=account_number,
            currency=currency,
            id=id,
            account_number_iban=account_number_iban,
            swift=swift,
            need_qr=need_qr,
            request_options=request_options,
        )
        return _response.data

    def get_bank_account(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> BankAccount:
        """
        Retrieves the details of an existing bank account.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.bank_account.get_bank_account(
            id=1,
        )
        """
        _response = self._raw_client.get_bank_account(id, request_options=request_options)
        return _response.data

    def update_bank_account(
        self,
        id_: int,
        *,
        name: str,
        account_number: str,
        currency: Currency,
        id: typing.Optional[int] = OMIT,
        account_number_iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        need_qr: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccount:
        """
        Update an existing bank accounts. Returns a bank account object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        account_number : str

        currency : Currency

        id : typing.Optional[int]

        account_number_iban : typing.Optional[str]

        swift : typing.Optional[str]

        need_qr : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            Bank account updated successfully.

        Examples
        --------
        from fern import Currency, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.bank_account.update_bank_account(
            id_=1,
            name="name",
            account_number="account_number",
            currency=Currency.AED,
        )
        """
        _response = self._raw_client.update_bank_account(
            id_,
            name=name,
            account_number=account_number,
            currency=currency,
            id=id,
            account_number_iban=account_number_iban,
            swift=swift,
            need_qr=need_qr,
            request_options=request_options,
        )
        return _response.data

    def delete_bank_account(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing bank account.

        Parameters
        ----------
        id : int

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
        )
        client.bank_account.delete_bank_account(
            id=1,
        )
        """
        _response = self._raw_client.delete_bank_account(id, request_options=request_options)
        return _response.data


class AsyncBankAccountClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBankAccountClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBankAccountClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBankAccountClient
        """
        return self._raw_client

    async def list_bank_account(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccountList:
        """
        Returns a list of your bank accounts. The bank accounts are returned sorted by creation date, with the most recent bank account appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccountList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.bank_account.list_bank_account()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bank_account(
            page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def create_bank_account(
        self,
        *,
        name: str,
        account_number: str,
        currency: Currency,
        id: typing.Optional[int] = OMIT,
        account_number_iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        need_qr: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccount:
        """
        Create a new bank account. Returns a bank account object if the create is succeded.

        Parameters
        ----------
        name : str

        account_number : str

        currency : Currency

        id : typing.Optional[int]

        account_number_iban : typing.Optional[str]

        swift : typing.Optional[str]

        need_qr : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            BankAccount created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.bank_account.create_bank_account(
                name="name",
                account_number="account_number",
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bank_account(
            name=name,
            account_number=account_number,
            currency=currency,
            id=id,
            account_number_iban=account_number_iban,
            swift=swift,
            need_qr=need_qr,
            request_options=request_options,
        )
        return _response.data

    async def get_bank_account(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BankAccount:
        """
        Retrieves the details of an existing bank account.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.bank_account.get_bank_account(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bank_account(id, request_options=request_options)
        return _response.data

    async def update_bank_account(
        self,
        id_: int,
        *,
        name: str,
        account_number: str,
        currency: Currency,
        id: typing.Optional[int] = OMIT,
        account_number_iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        need_qr: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankAccount:
        """
        Update an existing bank accounts. Returns a bank account object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        account_number : str

        currency : Currency

        id : typing.Optional[int]

        account_number_iban : typing.Optional[str]

        swift : typing.Optional[str]

        need_qr : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankAccount
            Bank account updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.bank_account.update_bank_account(
                id_=1,
                name="name",
                account_number="account_number",
                currency=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_bank_account(
            id_,
            name=name,
            account_number=account_number,
            currency=currency,
            id=id,
            account_number_iban=account_number_iban,
            swift=swift,
            need_qr=need_qr,
            request_options=request_options,
        )
        return _response.data

    async def delete_bank_account(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing bank account.

        Parameters
        ----------
        id : int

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
        )


        async def main() -> None:
            await client.bank_account.delete_bank_account(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bank_account(id, request_options=request_options)
        return _response.data
