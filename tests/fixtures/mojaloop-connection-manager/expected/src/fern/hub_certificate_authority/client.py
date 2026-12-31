

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.hub_ca_info import HubCaInfo
from .raw_client import AsyncRawHubCertificateAuthorityClient, RawHubCertificateAuthorityClient


OMIT = typing.cast(typing.Any, ...)


class HubCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHubCertificateAuthorityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHubCertificateAuthorityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHubCertificateAuthorityClient
        """
        return self._raw_client

    def get_hub_ca(self, *, request_options: typing.Optional[RequestOptions] = None) -> HubCaInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_certificate_authority.get_hub_ca()
        """
        _response = self._raw_client.get_hub_ca(request_options=request_options)
        return _response.data

    def create_internal_hub_ca(
        self,
        *,
        cn: str,
        o: str,
        ou: typing.Optional[str] = OMIT,
        c: typing.Optional[str] = OMIT,
        st: typing.Optional[str] = OMIT,
        l: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HubCaInfo:
        """
        Creates a new Hub CA.

        Parameters
        ----------
        cn : str
            Common Name

        o : str
            Organization

        ou : typing.Optional[str]
            Organizational Unit

        c : typing.Optional[str]
            Country

        st : typing.Optional[str]
            State

        l : typing.Optional[str]
            Location

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_certificate_authority.create_internal_hub_ca(
            cn="CN",
            o="O",
        )
        """
        _response = self._raw_client.create_internal_hub_ca(
            cn=cn, o=o, ou=ou, c=c, st=st, l=l, request_options=request_options
        )
        return _response.data

    def create_external_hub_ca(
        self,
        *,
        private_key: typing.Optional[str] = OMIT,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HubCaInfo:
        """
        Creates a new Hub CA.

        * rootCertificate: a root certificate used by the Hub. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The Hub uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The Hub uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        private_key : typing.Optional[str]
            PEM-encoded private key

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_certificate_authority.create_external_hub_ca()
        """
        _response = self._raw_client.create_external_hub_ca(
            private_key=private_key,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            request_options=request_options,
        )
        return _response.data

    def delete_hub_ca(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_certificate_authority.delete_hub_ca()
        """
        _response = self._raw_client.delete_hub_ca(request_options=request_options)
        return _response.data


class AsyncHubCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHubCertificateAuthorityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHubCertificateAuthorityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHubCertificateAuthorityClient
        """
        return self._raw_client

    async def get_hub_ca(self, *, request_options: typing.Optional[RequestOptions] = None) -> HubCaInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_certificate_authority.get_hub_ca()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_ca(request_options=request_options)
        return _response.data

    async def create_internal_hub_ca(
        self,
        *,
        cn: str,
        o: str,
        ou: typing.Optional[str] = OMIT,
        c: typing.Optional[str] = OMIT,
        st: typing.Optional[str] = OMIT,
        l: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HubCaInfo:
        """
        Creates a new Hub CA.

        Parameters
        ----------
        cn : str
            Common Name

        o : str
            Organization

        ou : typing.Optional[str]
            Organizational Unit

        c : typing.Optional[str]
            Country

        st : typing.Optional[str]
            State

        l : typing.Optional[str]
            Location

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_certificate_authority.create_internal_hub_ca(
                cn="CN",
                o="O",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_internal_hub_ca(
            cn=cn, o=o, ou=ou, c=c, st=st, l=l, request_options=request_options
        )
        return _response.data

    async def create_external_hub_ca(
        self,
        *,
        private_key: typing.Optional[str] = OMIT,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HubCaInfo:
        """
        Creates a new Hub CA.

        * rootCertificate: a root certificate used by the Hub. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The Hub uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The Hub uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        private_key : typing.Optional[str]
            PEM-encoded private key

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HubCaInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_certificate_authority.create_external_hub_ca()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_external_hub_ca(
            private_key=private_key,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            request_options=request_options,
        )
        return _response.data

    async def delete_hub_ca(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_certificate_authority.delete_hub_ca()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_ca(request_options=request_options)
        return _response.data
