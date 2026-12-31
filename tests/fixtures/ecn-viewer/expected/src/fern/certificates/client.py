

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ca_response import CaResponse
from ..types.certificate_list_response import CertificateListResponse
from ..types.certificate_renew_response import CertificateRenewResponse
from ..types.certificate_response import CertificateResponse
from .raw_client import AsyncRawCertificatesClient, RawCertificatesClient
from .types.certificate_create_request_ca import CertificateCreateRequestCa
from .types.create_certificate_from_yaml_response import CreateCertificateFromYamlResponse


OMIT = typing.cast(typing.Any, ...)


class CertificatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCertificatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCertificatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCertificatesClient
        """
        return self._raw_client

    def get_ca(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> CaResponse:
        """
        Parameters
        ----------
        name : str
            CA name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.get_ca(
            name="name",
        )
        """
        _response = self._raw_client.get_ca(name, request_options=request_options)
        return _response.data

    def delete_ca(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            CA name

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
        client.certificates.delete_ca(
            name="name",
        )
        """
        _response = self._raw_client.delete_ca(name, request_options=request_options)
        return _response.data

    def list_certificates(self, *, request_options: typing.Optional[RequestOptions] = None) -> CertificateListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.list_certificates()
        """
        _response = self._raw_client.list_certificates(request_options=request_options)
        return _response.data

    def create_certificate(
        self,
        *,
        name: str,
        subject: str,
        hosts: str,
        expiration: typing.Optional[int] = OMIT,
        ca: typing.Optional[CertificateCreateRequestCa] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateResponse:
        """
        Parameters
        ----------
        name : str
            Name of the certificate

        subject : str
            Subject of the certificate (CN)

        hosts : str
            Comma-separated list of hosts

        expiration : typing.Optional[int]
            Expiration time in milliseconds

        ca : typing.Optional[CertificateCreateRequestCa]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.create_certificate(
            name="name",
            subject="subject",
            hosts="hosts",
        )
        """
        _response = self._raw_client.create_certificate(
            name=name, subject=subject, hosts=hosts, expiration=expiration, ca=ca, request_options=request_options
        )
        return _response.data

    def list_expiring_certificates(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateListResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days ahead to check for expiration (default 30)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.list_expiring_certificates()
        """
        _response = self._raw_client.list_expiring_certificates(days=days, request_options=request_options)
        return _response.data

    def get_certificate(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateResponse:
        """
        Parameters
        ----------
        name : str
            Certificate name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.get_certificate(
            name="name",
        )
        """
        _response = self._raw_client.get_certificate(name, request_options=request_options)
        return _response.data

    def delete_certificate(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Certificate name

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
        client.certificates.delete_certificate(
            name="name",
        )
        """
        _response = self._raw_client.delete_certificate(name, request_options=request_options)
        return _response.data

    def renew_certificate(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateRenewResponse:
        """
        Parameters
        ----------
        name : str
            Certificate name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateRenewResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.renew_certificate(
            name="name",
        )
        """
        _response = self._raw_client.renew_certificate(name, request_options=request_options)
        return _response.data

    def create_certificate_from_yaml(
        self, *, certificate: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateCertificateFromYamlResponse:
        """
        Parameters
        ----------
        certificate : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCertificateFromYamlResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.certificates.create_certificate_from_yaml()
        """
        _response = self._raw_client.create_certificate_from_yaml(
            certificate=certificate, request_options=request_options
        )
        return _response.data


class AsyncCertificatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCertificatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCertificatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCertificatesClient
        """
        return self._raw_client

    async def get_ca(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> CaResponse:
        """
        Parameters
        ----------
        name : str
            CA name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.get_ca(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ca(name, request_options=request_options)
        return _response.data

    async def delete_ca(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            CA name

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
            await client.certificates.delete_ca(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_ca(name, request_options=request_options)
        return _response.data

    async def list_certificates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.list_certificates()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_certificates(request_options=request_options)
        return _response.data

    async def create_certificate(
        self,
        *,
        name: str,
        subject: str,
        hosts: str,
        expiration: typing.Optional[int] = OMIT,
        ca: typing.Optional[CertificateCreateRequestCa] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateResponse:
        """
        Parameters
        ----------
        name : str
            Name of the certificate

        subject : str
            Subject of the certificate (CN)

        hosts : str
            Comma-separated list of hosts

        expiration : typing.Optional[int]
            Expiration time in milliseconds

        ca : typing.Optional[CertificateCreateRequestCa]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.create_certificate(
                name="name",
                subject="subject",
                hosts="hosts",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_certificate(
            name=name, subject=subject, hosts=hosts, expiration=expiration, ca=ca, request_options=request_options
        )
        return _response.data

    async def list_expiring_certificates(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateListResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days ahead to check for expiration (default 30)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.list_expiring_certificates()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_expiring_certificates(days=days, request_options=request_options)
        return _response.data

    async def get_certificate(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateResponse:
        """
        Parameters
        ----------
        name : str
            Certificate name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.get_certificate(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_certificate(name, request_options=request_options)
        return _response.data

    async def delete_certificate(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Certificate name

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
            await client.certificates.delete_certificate(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_certificate(name, request_options=request_options)
        return _response.data

    async def renew_certificate(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CertificateRenewResponse:
        """
        Parameters
        ----------
        name : str
            Certificate name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateRenewResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.renew_certificate(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.renew_certificate(name, request_options=request_options)
        return _response.data

    async def create_certificate_from_yaml(
        self, *, certificate: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateCertificateFromYamlResponse:
        """
        Parameters
        ----------
        certificate : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCertificateFromYamlResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.certificates.create_certificate_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_certificate_from_yaml(
            certificate=certificate, request_options=request_options
        )
        return _response.data
