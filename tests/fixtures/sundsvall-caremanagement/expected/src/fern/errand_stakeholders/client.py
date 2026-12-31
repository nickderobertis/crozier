

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.contact_channel import ContactChannel
from ..types.stakeholder import Stakeholder
from .raw_client import AsyncRawErrandStakeholdersClient, RawErrandStakeholdersClient


OMIT = typing.cast(typing.Any, ...)


class ErrandStakeholdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrandStakeholdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrandStakeholdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrandStakeholdersClient
        """
        return self._raw_client

    def read_stakeholders(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Stakeholder]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Stakeholder]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_stakeholders.read_stakeholders(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_stakeholders(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def create_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new stakeholder on the errand

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_stakeholders.create_stakeholder(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.create_stakeholder(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            external_id=external_id,
            external_id_type=external_id_type,
            role=role,
            first_name=first_name,
            last_name=last_name,
            organization_name=organization_name,
            address=address,
            care_of=care_of,
            zip_code=zip_code,
            city=city,
            country=country,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data

    def read_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stakeholder:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stakeholder
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_stakeholders.read_stakeholder(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            stakeholder_id="stakeholderId",
        )
        """
        _response = self._raw_client.read_stakeholder(
            municipality_id, namespace, errand_id, stakeholder_id, request_options=request_options
        )
        return _response.data

    def delete_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_stakeholders.delete_stakeholder(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            stakeholder_id="stakeholderId",
        )
        """
        _response = self._raw_client.delete_stakeholder(
            municipality_id, namespace, errand_id, stakeholder_id, request_options=request_options
        )
        return _response.data

    def update_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_stakeholders.update_stakeholder(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            stakeholder_id="stakeholderId",
        )
        """
        _response = self._raw_client.update_stakeholder(
            municipality_id,
            namespace,
            errand_id,
            stakeholder_id,
            id=id,
            external_id=external_id,
            external_id_type=external_id_type,
            role=role,
            first_name=first_name,
            last_name=last_name,
            organization_name=organization_name,
            address=address,
            care_of=care_of,
            zip_code=zip_code,
            city=city,
            country=country,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data


class AsyncErrandStakeholdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrandStakeholdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrandStakeholdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrandStakeholdersClient
        """
        return self._raw_client

    async def read_stakeholders(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Stakeholder]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Stakeholder]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_stakeholders.read_stakeholders(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_stakeholders(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def create_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new stakeholder on the errand

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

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
            await client.errand_stakeholders.create_stakeholder(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_stakeholder(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            external_id=external_id,
            external_id_type=external_id_type,
            role=role,
            first_name=first_name,
            last_name=last_name,
            organization_name=organization_name,
            address=address,
            care_of=care_of,
            zip_code=zip_code,
            city=city,
            country=country,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data

    async def read_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stakeholder:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stakeholder
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_stakeholders.read_stakeholder(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                stakeholder_id="stakeholderId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_stakeholder(
            municipality_id, namespace, errand_id, stakeholder_id, request_options=request_options
        )
        return _response.data

    async def delete_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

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
            await client.errand_stakeholders.delete_stakeholder(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                stakeholder_id="stakeholderId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_stakeholder(
            municipality_id, namespace, errand_id, stakeholder_id, request_options=request_options
        )
        return _response.data

    async def update_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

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
            await client.errand_stakeholders.update_stakeholder(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                stakeholder_id="stakeholderId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_stakeholder(
            municipality_id,
            namespace,
            errand_id,
            stakeholder_id,
            id=id,
            external_id=external_id,
            external_id_type=external_id_type,
            role=role,
            first_name=first_name,
            last_name=last_name,
            organization_name=organization_name,
            address=address,
            care_of=care_of,
            zip_code=zip_code,
            city=city,
            country=country,
            contact_channels=contact_channels,
            request_options=request_options,
        )
        return _response.data
