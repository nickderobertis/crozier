

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.partner import Partner
from ..types.partner_custom_billing_settings import PartnerCustomBillingSettings
from ..types.partner_list import PartnerList
from ..types.partner_tax_type import PartnerTaxType
from .raw_client import AsyncRawPartnerClient, RawPartnerClient


OMIT = typing.cast(typing.Any, ...)


class PartnerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPartnerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPartnerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPartnerClient
        """
        return self._raw_client

    def list_partner(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnerList:
        """
        Returns a list of your partners. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.partner.list_partner()
        """
        _response = self._raw_client.list_partner(
            page=page, per_page=per_page, query=query, request_options=request_options
        )
        return _response.data

    def create_partner(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Partner:
        """
        Create a new partner. Returns a partner object if the create is succeded.

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Partner created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.partner.create_partner()
        """
        _response = self._raw_client.create_partner(
            id=id,
            name=name,
            address=address,
            emails=emails,
            taxcode=taxcode,
            iban=iban,
            swift=swift,
            account_number=account_number,
            phone=phone,
            general_ledger_number=general_ledger_number,
            tax_type=tax_type,
            custom_billing_settings=custom_billing_settings,
            group_member_tax_number=group_member_tax_number,
            request_options=request_options,
        )
        return _response.data

    def get_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Partner:
        """
        Retrieves the details of an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.partner.get_partner(
            id=1,
        )
        """
        _response = self._raw_client.get_partner(id, request_options=request_options)
        return _response.data

    def update_partner(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Partner:
        """
        Update an existing partner. Returns a partner object if the update is succeded.

        Parameters
        ----------
        id_ : int

        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Partner updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.partner.update_partner(
            id_=1,
        )
        """
        _response = self._raw_client.update_partner(
            id_,
            id=id,
            name=name,
            address=address,
            emails=emails,
            taxcode=taxcode,
            iban=iban,
            swift=swift,
            account_number=account_number,
            phone=phone,
            general_ledger_number=general_ledger_number,
            tax_type=tax_type,
            custom_billing_settings=custom_billing_settings,
            group_member_tax_number=group_member_tax_number,
            request_options=request_options,
        )
        return _response.data

    def delete_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing partner.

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
        client.partner.delete_partner(
            id=1,
        )
        """
        _response = self._raw_client.delete_partner(id, request_options=request_options)
        return _response.data


class AsyncPartnerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPartnerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPartnerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPartnerClient
        """
        return self._raw_client

    async def list_partner(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnerList:
        """
        Returns a list of your partners. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.partner.list_partner()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_partner(
            page=page, per_page=per_page, query=query, request_options=request_options
        )
        return _response.data

    async def create_partner(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Partner:
        """
        Create a new partner. Returns a partner object if the create is succeded.

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Partner created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.partner.create_partner()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_partner(
            id=id,
            name=name,
            address=address,
            emails=emails,
            taxcode=taxcode,
            iban=iban,
            swift=swift,
            account_number=account_number,
            phone=phone,
            general_ledger_number=general_ledger_number,
            tax_type=tax_type,
            custom_billing_settings=custom_billing_settings,
            group_member_tax_number=group_member_tax_number,
            request_options=request_options,
        )
        return _response.data

    async def get_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Partner:
        """
        Retrieves the details of an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.partner.get_partner(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_partner(id, request_options=request_options)
        return _response.data

    async def update_partner(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Partner:
        """
        Update an existing partner. Returns a partner object if the update is succeded.

        Parameters
        ----------
        id_ : int

        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Partner
            Partner updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.partner.update_partner(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_partner(
            id_,
            id=id,
            name=name,
            address=address,
            emails=emails,
            taxcode=taxcode,
            iban=iban,
            swift=swift,
            account_number=account_number,
            phone=phone,
            general_ledger_number=general_ledger_number,
            tax_type=tax_type,
            custom_billing_settings=custom_billing_settings,
            group_member_tax_number=group_member_tax_number,
            request_options=request_options,
        )
        return _response.data

    async def delete_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing partner.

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
            await client.partner.delete_partner(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_partner(id, request_options=request_options)
        return _response.data
