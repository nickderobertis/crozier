

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.proxy_check import ProxyCheck
from .raw_client import AsyncRawProxyChecksClient, RawProxyChecksClient


OMIT = typing.cast(typing.Any, ...)


class ProxyChecksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProxyChecksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProxyChecksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProxyChecksClient
        """
        return self._raw_client

    def proxy_checks_verify_proxy_configuration(
        self,
        *,
        domain_id: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProxyCheck:
        """
        This endpoint can be used to validate that a proxy-enabled domain is operational.
        It tries to verify that the proxy URL provided in the parameters maps to a functional proxy that can reach the Clerk Frontend API.

        You can use this endpoint before you set a proxy URL for a domain. This way you can ensure that switching to proxy-based
        configuration will not lead to downtime for your instance.

        The `proxy_url` parameter allows for testing proxy configurations for domains that don't have a proxy URL yet, or operate on
        a different proxy URL than the one provided. It can also be used to re-validate a domain that is already configured to work with a proxy.

        Parameters
        ----------
        domain_id : typing.Optional[str]
            The ID of the domain that will be updated.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. e.g. https://example.com/__clerk

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProxyCheck
            Health check information about a domain's proxy configuration validation attempt.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.proxy_checks.proxy_checks_verify_proxy_configuration()
        """
        _response = self._raw_client.proxy_checks_verify_proxy_configuration(
            domain_id=domain_id, proxy_url=proxy_url, request_options=request_options
        )
        return _response.data


class AsyncProxyChecksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProxyChecksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProxyChecksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProxyChecksClient
        """
        return self._raw_client

    async def proxy_checks_verify_proxy_configuration(
        self,
        *,
        domain_id: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProxyCheck:
        """
        This endpoint can be used to validate that a proxy-enabled domain is operational.
        It tries to verify that the proxy URL provided in the parameters maps to a functional proxy that can reach the Clerk Frontend API.

        You can use this endpoint before you set a proxy URL for a domain. This way you can ensure that switching to proxy-based
        configuration will not lead to downtime for your instance.

        The `proxy_url` parameter allows for testing proxy configurations for domains that don't have a proxy URL yet, or operate on
        a different proxy URL than the one provided. It can also be used to re-validate a domain that is already configured to work with a proxy.

        Parameters
        ----------
        domain_id : typing.Optional[str]
            The ID of the domain that will be updated.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. e.g. https://example.com/__clerk

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProxyCheck
            Health check information about a domain's proxy configuration validation attempt.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.proxy_checks.proxy_checks_verify_proxy_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.proxy_checks_verify_proxy_configuration(
            domain_id=domain_id, proxy_url=proxy_url, request_options=request_options
        )
        return _response.data
