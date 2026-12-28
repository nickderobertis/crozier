

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authority_provider_instance_dto import AuthorityProviderInstanceDto
from ..types.base_attribute_dto import BaseAttributeDto
from ..types.ca_certificates_response_dto import CaCertificatesResponseDto
from ..types.certificate_revocation_list_response_dto import CertificateRevocationListResponseDto
from ..types.request_attribute import RequestAttribute
from .raw_client import AsyncRawAuthorityManagementClient, RawAuthorityManagementClient


OMIT = typing.cast(typing.Any, ...)


class AuthorityManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthorityManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthorityManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthorityManagementClient
        """
        return self._raw_client

    def list_authority_instances(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuthorityProviderInstanceDto]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuthorityProviderInstanceDto]
            Authority instance list retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.list_authority_instances()
        """
        _response = self._raw_client.list_authority_instances(request_options=request_options)
        return _response.data

    def create_authority_instance(
        self,
        *,
        name: str,
        kind: str,
        attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        name : str
            Authority instance name

        kind : str
            Kind of Authority instance

        attributes : typing.Sequence[RequestAttribute]
            List of Authority instance Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance created

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.create_authority_instance(
            name="name",
            kind="kind",
            attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.create_authority_instance(
            name=name, kind=kind, attributes=attributes, request_options=request_options
        )
        return _response.data

    def get_authority_instance(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.get_authority_instance(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_authority_instance(uuid_, request_options=request_options)
        return _response.data

    def update_authority_instance(
        self,
        uuid_: str,
        *,
        name: str,
        kind: str,
        attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        name : str
            Authority instance name

        kind : str
            Kind of Authority instance

        attributes : typing.Sequence[RequestAttribute]
            List of Authority instance Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance updated

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.update_authority_instance(
            uuid_="uuid",
            name="name",
            kind="kind",
            attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.update_authority_instance(
            uuid_, name=name, kind=kind, attributes=attributes, request_options=request_options
        )
        return _response.data

    def remove_authority_instance(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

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
        client.authority_management.remove_authority_instance(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.remove_authority_instance(uuid_, request_options=request_options)
        return _response.data

    def validate_ra_profile_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.validate_ra_profile_attributes(
            uuid_="uuid",
            request=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.validate_ra_profile_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    def get_crl(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        delta: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateRevocationListResponseDto:
        """
        Returns the latest CRL for the Authority Instance. If delta is true, the delta CRL is returned, otherwise the full CRL is returned. When the CRL is not available for Authority Instance, null data is returned.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        delta : typing.Optional[bool]
            If true, the delta CRL is returned, otherwise the full CRL is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateRevocationListResponseDto
            CRL retrieved

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.get_crl(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.get_crl(
            uuid_, ra_profile_attributes=ra_profile_attributes, delta=delta, request_options=request_options
        )
        return _response.data

    def get_ca_certificates(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaCertificatesResponseDto:
        """
        Returns the Authority Instance's certificate chain. The chain is returned as a list of Base64 encoded certificates, starting with the Authority Instance's certificate and ending with the root certificate, if available.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaCertificatesResponseDto
            Authority Instance's certificate chain retrieved

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.get_ca_certificates(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.get_ca_certificates(
            uuid_, ra_profile_attributes=ra_profile_attributes, request_options=request_options
        )
        return _response.data

    def list_ra_profile_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            RA Profile Attributes retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authority_management.list_ra_profile_attributes(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.list_ra_profile_attributes(uuid_, request_options=request_options)
        return _response.data

    def get_connection(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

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
        client.authority_management.get_connection(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_connection(uuid_, request_options=request_options)
        return _response.data


class AsyncAuthorityManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthorityManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthorityManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthorityManagementClient
        """
        return self._raw_client

    async def list_authority_instances(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AuthorityProviderInstanceDto]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AuthorityProviderInstanceDto]
            Authority instance list retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.list_authority_instances()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_authority_instances(request_options=request_options)
        return _response.data

    async def create_authority_instance(
        self,
        *,
        name: str,
        kind: str,
        attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        name : str
            Authority instance name

        kind : str
            Kind of Authority instance

        attributes : typing.Sequence[RequestAttribute]
            List of Authority instance Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.create_authority_instance(
                name="name",
                kind="kind",
                attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_authority_instance(
            name=name, kind=kind, attributes=attributes, request_options=request_options
        )
        return _response.data

    async def get_authority_instance(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.get_authority_instance(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_authority_instance(uuid_, request_options=request_options)
        return _response.data

    async def update_authority_instance(
        self,
        uuid_: str,
        *,
        name: str,
        kind: str,
        attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorityProviderInstanceDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        name : str
            Authority instance name

        kind : str
            Kind of Authority instance

        attributes : typing.Sequence[RequestAttribute]
            List of Authority instance Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorityProviderInstanceDto
            Authority instance updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.update_authority_instance(
                uuid_="uuid",
                name="name",
                kind="kind",
                attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_authority_instance(
            uuid_, name=name, kind=kind, attributes=attributes, request_options=request_options
        )
        return _response.data

    async def remove_authority_instance(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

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
            await client.authority_management.remove_authority_instance(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_authority_instance(uuid_, request_options=request_options)
        return _response.data

    async def validate_ra_profile_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.validate_ra_profile_attributes(
                uuid_="uuid",
                request=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_ra_profile_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    async def get_crl(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        delta: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateRevocationListResponseDto:
        """
        Returns the latest CRL for the Authority Instance. If delta is true, the delta CRL is returned, otherwise the full CRL is returned. When the CRL is not available for Authority Instance, null data is returned.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        delta : typing.Optional[bool]
            If true, the delta CRL is returned, otherwise the full CRL is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateRevocationListResponseDto
            CRL retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.get_crl(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_crl(
            uuid_, ra_profile_attributes=ra_profile_attributes, delta=delta, request_options=request_options
        )
        return _response.data

    async def get_ca_certificates(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaCertificatesResponseDto:
        """
        Returns the Authority Instance's certificate chain. The chain is returned as a list of Base64 encoded certificates, starting with the Authority Instance's certificate and ending with the root certificate, if available.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaCertificatesResponseDto
            Authority Instance's certificate chain retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.get_ca_certificates(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ca_certificates(
            uuid_, ra_profile_attributes=ra_profile_attributes, request_options=request_options
        )
        return _response.data

    async def list_ra_profile_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            RA Profile Attributes retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authority_management.list_ra_profile_attributes(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_ra_profile_attributes(uuid_, request_options=request_options)
        return _response.data

    async def get_connection(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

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
            await client.authority_management.get_connection(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connection(uuid_, request_options=request_options)
        return _response.data
