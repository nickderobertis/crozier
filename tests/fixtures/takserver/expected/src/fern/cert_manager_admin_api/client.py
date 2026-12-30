

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_tak_cert import ApiResponseListTakCert
from ..types.api_response_tak_cert import ApiResponseTakCert
from .raw_client import AsyncRawCertManagerAdminApiClient, RawCertManagerAdminApiClient


class CertManagerAdminApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCertManagerAdminApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCertManagerAdminApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCertManagerAdminApiClient
        """
        return self._raw_client

    def get_all1(
        self, *, username: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_all1()
        """
        _response = self._raw_client.get_all1(username=username, request_options=request_options)
        return _response.data

    def get_certificate(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseTakCert:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_certificate(
            hash="hash",
        )
        """
        _response = self._raw_client.get_certificate(hash, request_options=request_options)
        return _response.data

    def revoke_certificate(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseTakCert:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.revoke_certificate(
            hash="hash",
        )
        """
        _response = self._raw_client.revoke_certificate(hash, request_options=request_options)
        return _response.data

    def download_certificate(self, hash: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        hash : str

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
        client.cert_manager_admin_api.download_certificate(
            hash="hash",
        )
        """
        _response = self._raw_client.download_certificate(hash, request_options=request_options)
        return _response.data

    def get_revoked(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_revoked()
        """
        _response = self._raw_client.get_revoked(request_options=request_options)
        return _response.data

    def get_replaced(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_replaced()
        """
        _response = self._raw_client.get_replaced(request_options=request_options)
        return _response.data

    def get_expired(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_expired()
        """
        _response = self._raw_client.get_expired(request_options=request_options)
        return _response.data

    def download_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
        client.cert_manager_admin_api.download_certificates(
            ids="ids",
        )
        """
        _response = self._raw_client.download_certificates(ids, request_options=request_options)
        return _response.data

    def get_active(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cert_manager_admin_api.get_active()
        """
        _response = self._raw_client.get_active(request_options=request_options)
        return _response.data

    def revoke_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
        client.cert_manager_admin_api.revoke_certificates(
            ids="ids",
        )
        """
        _response = self._raw_client.revoke_certificates(ids, request_options=request_options)
        return _response.data

    def delete_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
        client.cert_manager_admin_api.delete_certificates(
            ids="ids",
        )
        """
        _response = self._raw_client.delete_certificates(ids, request_options=request_options)
        return _response.data


class AsyncCertManagerAdminApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCertManagerAdminApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCertManagerAdminApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCertManagerAdminApiClient
        """
        return self._raw_client

    async def get_all1(
        self, *, username: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_all1()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all1(username=username, request_options=request_options)
        return _response.data

    async def get_certificate(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseTakCert:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_certificate(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_certificate(hash, request_options=request_options)
        return _response.data

    async def revoke_certificate(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseTakCert:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.revoke_certificate(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_certificate(hash, request_options=request_options)
        return _response.data

    async def download_certificate(self, hash: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        hash : str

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
            await client.cert_manager_admin_api.download_certificate(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_certificate(hash, request_options=request_options)
        return _response.data

    async def get_revoked(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_revoked()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_revoked(request_options=request_options)
        return _response.data

    async def get_replaced(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_replaced()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_replaced(request_options=request_options)
        return _response.data

    async def get_expired(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_expired()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_expired(request_options=request_options)
        return _response.data

    async def download_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
            await client.cert_manager_admin_api.download_certificates(
                ids="ids",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_certificates(ids, request_options=request_options)
        return _response.data

    async def get_active(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListTakCert:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTakCert
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cert_manager_admin_api.get_active()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active(request_options=request_options)
        return _response.data

    async def revoke_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
            await client.cert_manager_admin_api.revoke_certificates(
                ids="ids",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_certificates(ids, request_options=request_options)
        return _response.data

    async def delete_certificates(self, ids: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        ids : str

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
            await client.cert_manager_admin_api.delete_certificates(
                ids="ids",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_certificates(ids, request_options=request_options)
        return _response.data
