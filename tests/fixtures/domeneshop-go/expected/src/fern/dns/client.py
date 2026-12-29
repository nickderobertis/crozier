

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dns_record import DnsRecord
from ..types.domains_domain_id_dns_post201response import DomainsDomainIdDnsPost201Response
from .raw_client import AsyncRawDnsClient, RawDnsClient


OMIT = typing.cast(typing.Any, ...)


class DnsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDnsClient
        """
        return self._raw_client

    def get_dns_records(
        self,
        domain_id: int,
        *,
        host: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DnsRecord]:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : typing.Optional[str]
            Only return records whose `host` field matches this string

        type : typing.Optional[str]
            Only return records whose `type` field matches this string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DnsRecord]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.dns.get_dns_records(
            domain_id=1,
            host="www",
            type="A",
        )
        """
        _response = self._raw_client.get_dns_records(domain_id, host=host, type=type, request_options=request_options)
        return _response.data

    def add_dns_record(
        self, domain_id: int, *, request: DnsRecord, request_options: typing.Optional[RequestOptions] = None
    ) -> DomainsDomainIdDnsPost201Response:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        request : DnsRecord

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainsDomainIdDnsPost201Response
            Successful operation

        Examples
        --------
        from fern import A, AType, FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.dns.add_dns_record(
            domain_id=1,
            request=A(
                id=1,
                host="@",
                ttl=48489,
                type=AType.A,
                data="data",
            ),
        )
        """
        _response = self._raw_client.add_dns_record(domain_id, request=request, request_options=request_options)
        return _response.data

    def get_record_by_id(
        self, domain_id: int, record_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsRecord:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsRecord
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.dns.get_record_by_id(
            domain_id=1,
            record_id=1,
        )
        """
        _response = self._raw_client.get_record_by_id(domain_id, record_id, request_options=request_options)
        return _response.data

    def update_dns_record_by_id(
        self,
        domain_id: int,
        record_id: int,
        *,
        request: DnsRecord,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

        request : DnsRecord

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import A, AType, FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.dns.update_dns_record_by_id(
            domain_id=1,
            record_id=1,
            request=A(
                id=1,
                host="@",
                ttl=48489,
                type=AType.A,
                data="data",
            ),
        )
        """
        _response = self._raw_client.update_dns_record_by_id(
            domain_id, record_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_dns_record_by_id(
        self, domain_id: int, record_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.dns.delete_dns_record_by_id(
            domain_id=1,
            record_id=1,
        )
        """
        _response = self._raw_client.delete_dns_record_by_id(domain_id, record_id, request_options=request_options)
        return _response.data


class AsyncDnsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDnsClient
        """
        return self._raw_client

    async def get_dns_records(
        self,
        domain_id: int,
        *,
        host: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DnsRecord]:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : typing.Optional[str]
            Only return records whose `host` field matches this string

        type : typing.Optional[str]
            Only return records whose `type` field matches this string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DnsRecord]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.dns.get_dns_records(
                domain_id=1,
                host="www",
                type="A",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dns_records(
            domain_id, host=host, type=type, request_options=request_options
        )
        return _response.data

    async def add_dns_record(
        self, domain_id: int, *, request: DnsRecord, request_options: typing.Optional[RequestOptions] = None
    ) -> DomainsDomainIdDnsPost201Response:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        request : DnsRecord

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainsDomainIdDnsPost201Response
            Successful operation

        Examples
        --------
        import asyncio

        from fern import A, AsyncFernApi, AType

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.dns.add_dns_record(
                domain_id=1,
                request=A(
                    id=1,
                    host="@",
                    ttl=48489,
                    type=AType.A,
                    data="data",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_dns_record(domain_id, request=request, request_options=request_options)
        return _response.data

    async def get_record_by_id(
        self, domain_id: int, record_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DnsRecord:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DnsRecord
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.dns.get_record_by_id(
                domain_id=1,
                record_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_record_by_id(domain_id, record_id, request_options=request_options)
        return _response.data

    async def update_dns_record_by_id(
        self,
        domain_id: int,
        record_id: int,
        *,
        request: DnsRecord,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

        request : DnsRecord

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import A, AsyncFernApi, AType

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.dns.update_dns_record_by_id(
                domain_id=1,
                record_id=1,
                request=A(
                    id=1,
                    host="@",
                    ttl=48489,
                    type=AType.A,
                    data="data",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dns_record_by_id(
            domain_id, record_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_dns_record_by_id(
        self, domain_id: int, record_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        record_id : int
            ID of DNS record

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.dns.delete_dns_record_by_id(
                domain_id=1,
                record_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dns_record_by_id(
            domain_id, record_id, request_options=request_options
        )
        return _response.data
