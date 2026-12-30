

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.contact_channel import ContactChannel
from ..types.contact_setting import ContactSetting
from ..types.multi_value_map_string_string import MultiValueMapStringString
from .raw_client import AsyncRawContactSettingsClient, RawContactSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ContactSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactSettingsClient
        """
        return self._raw_client

    def find_by_party_id_and_query_filter(
        self,
        municipality_id: str,
        *,
        party_id: str,
        query: MultiValueMapStringString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party-ID

        query : MultiValueMapStringString
            Filter query parameters. Only delegates that matches (i.e. has matching delegate filters) the specified query will be included in the result.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        from fern import FernApi, MultiValueMapStringString

        client = FernApi()
        client.contact_settings.find_by_party_id_and_query_filter(
            municipality_id="municipalityId",
            party_id="partyId",
            query=MultiValueMapStringString(),
        )
        """
        _response = self._raw_client.find_by_party_id_and_query_filter(
            municipality_id, party_id=party_id, query=query, request_options=request_options
        )
        return _response.data

    def create(
        self,
        municipality_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        created_by_id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : typing.Optional[str]
            ID of the person or organization to whom the contact setting applies. Set to null when creating a 'virtual' contact setting.

        created_by_id : typing.Optional[str]
            ID of the contact setting that created this instance. Mandatory for virtual contact settings.

        alias : typing.Optional[str]
            Alias for this contact setting

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            List of contact channels connected to this contact setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.create(
            municipality_id="municipalityId",
        )
        """
        _response = self._raw_client.create(
            municipality_id,
            party_id=party_id,
            created_by_id=created_by_id,
            alias=alias,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data

    def read(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContactSetting:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactSetting
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.read(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.read(municipality_id, id, request_options=request_options)
        return _response.data

    def delete(self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.delete(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.delete(municipality_id, id, request_options=request_options)
        return _response.data

    def update(
        self,
        municipality_id: str,
        id: str,
        *,
        alias: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactSetting:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        alias : typing.Optional[str]
            Alias for this contact setting

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            List of contact channels connected to this contact setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactSetting
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.update(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.update(
            municipality_id, id, alias=alias, contact_channels=contact_channels, request_options=request_options
        )
        return _response.data

    def read_children(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.read_children(
            municipality_id="municipalityId",
            id="81471222-5798-11e9-ae24-57fa13b361e1",
        )
        """
        _response = self._raw_client.read_children(municipality_id, id, request_options=request_options)
        return _response.data

    def find_by_destination(
        self, municipality_id: str, *, destination: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        destination : str
            destination of contact channel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_settings.find_by_destination(
            municipality_id="municipalityId",
            destination="0701740605",
        )
        """
        _response = self._raw_client.find_by_destination(
            municipality_id, destination=destination, request_options=request_options
        )
        return _response.data


class AsyncContactSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactSettingsClient
        """
        return self._raw_client

    async def find_by_party_id_and_query_filter(
        self,
        municipality_id: str,
        *,
        party_id: str,
        query: MultiValueMapStringString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party-ID

        query : MultiValueMapStringString
            Filter query parameters. Only delegates that matches (i.e. has matching delegate filters) the specified query will be included in the result.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MultiValueMapStringString

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.find_by_party_id_and_query_filter(
                municipality_id="municipalityId",
                party_id="partyId",
                query=MultiValueMapStringString(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_by_party_id_and_query_filter(
            municipality_id, party_id=party_id, query=query, request_options=request_options
        )
        return _response.data

    async def create(
        self,
        municipality_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        created_by_id: typing.Optional[str] = OMIT,
        alias: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : typing.Optional[str]
            ID of the person or organization to whom the contact setting applies. Set to null when creating a 'virtual' contact setting.

        created_by_id : typing.Optional[str]
            ID of the contact setting that created this instance. Mandatory for virtual contact settings.

        alias : typing.Optional[str]
            Alias for this contact setting

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            List of contact channels connected to this contact setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.create(
                municipality_id="municipalityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            municipality_id,
            party_id=party_id,
            created_by_id=created_by_id,
            alias=alias,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data

    async def read(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContactSetting:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactSetting
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.read(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read(municipality_id, id, request_options=request_options)
        return _response.data

    async def delete(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.delete(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(municipality_id, id, request_options=request_options)
        return _response.data

    async def update(
        self,
        municipality_id: str,
        id: str,
        *,
        alias: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactSetting:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        alias : typing.Optional[str]
            Alias for this contact setting

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            List of contact channels connected to this contact setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactSetting
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.update(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            municipality_id, id, alias=alias, contact_channels=contact_channels, request_options=request_options
        )
        return _response.data

    async def read_children(
        self, municipality_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        id : str
            Contact setting ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.read_children(
                municipality_id="municipalityId",
                id="81471222-5798-11e9-ae24-57fa13b361e1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_children(municipality_id, id, request_options=request_options)
        return _response.data

    async def find_by_destination(
        self, municipality_id: str, *, destination: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContactSetting]:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        destination : str
            destination of contact channel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContactSetting]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_settings.find_by_destination(
                municipality_id="municipalityId",
                destination="0701740605",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_by_destination(
            municipality_id, destination=destination, request_options=request_options
        )
        return _response.data
