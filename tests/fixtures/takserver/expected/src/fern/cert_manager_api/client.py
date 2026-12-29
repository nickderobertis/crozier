

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCertManagerApiClient, RawCertManagerApiClient


OMIT = typing.cast(typing.Any, ...)


class CertManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCertManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCertManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCertManagerApiClient
        """
        return self._raw_client

    def sign_client_cert(
        self,
        *,
        request: str,
        client_uid: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : str

        client_uid : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_api.sign_client_cert(
            request="string",
        )
        """
        _response = self._raw_client.sign_client_cert(
            request=request, client_uid=client_uid, version=version, request_options=request_options
        )
        return _response.data

    def sign_client_cert_v2(
        self,
        *,
        request: str,
        client_uid: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : str

        client_uid : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_api.sign_client_cert_v2(
            request="string",
        )
        """
        _response = self._raw_client.sign_client_cert_v2(
            request=request, client_uid=client_uid, version=version, request_options=request_options
        )
        return _response.data

    def make_key_store(
        self,
        *,
        cn: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        cn : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_api.make_key_store()
        """
        _response = self._raw_client.make_key_store(cn=cn, password=password, request_options=request_options)
        return _response.data

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_api.get_config()
        """
        _response = self._raw_client.get_config(request_options=request_options)
        return _response.data


class AsyncCertManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCertManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCertManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCertManagerApiClient
        """
        return self._raw_client

    async def sign_client_cert(
        self,
        *,
        request: str,
        client_uid: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : str

        client_uid : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_api.sign_client_cert(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_client_cert(
            request=request, client_uid=client_uid, version=version, request_options=request_options
        )
        return _response.data

    async def sign_client_cert_v2(
        self,
        *,
        request: str,
        client_uid: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        request : str

        client_uid : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_api.sign_client_cert_v2(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_client_cert_v2(
            request=request, client_uid=client_uid, version=version, request_options=request_options
        )
        return _response.data

    async def make_key_store(
        self,
        *,
        cn: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        cn : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_api.make_key_store()


        asyncio.run(main())
        """
        _response = await self._raw_client.make_key_store(cn=cn, password=password, request_options=request_options)
        return _response.data

    async def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_api.get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(request_options=request_options)
        return _response.data
