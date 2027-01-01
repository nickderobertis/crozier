

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dfspjws_cert import DfspjwsCert
from ..types.jws_cert import JwsCert
from .raw_client import AsyncRawJwsCertificatesConfigurationClient, RawJwsCertificatesConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class JwsCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJwsCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJwsCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJwsCertificatesConfigurationClient
        """
        return self._raw_client

    def get_hub_jws_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jws_certificates_configuration.get_hub_jws_certs()
        """
        _response = self._raw_client.get_hub_jws_certs(request_options=request_options)
        return _response.data

    def set_hub_jws_certs(
        self,
        *,
        public_key: str,
        created_at: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        public_key : str
            PEM-encoded JWS public key

        created_at : typing.Optional[float]
            Creation timestamp in unix time format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jws_certificates_configuration.set_hub_jws_certs(
            public_key="publicKey",
        )
        """
        _response = self._raw_client.set_hub_jws_certs(
            public_key=public_key, created_at=created_at, request_options=request_options
        )
        return _response.data

    def rotate_hub_jws_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Triggers rotation of the Hub JWS certificate.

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
        client.jws_certificates_configuration.rotate_hub_jws_certs()
        """
        _response = self._raw_client.rotate_hub_jws_certs(request_options=request_options)
        return _response.data

    def get_all_dfsp_jws_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspjwsCert]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspjwsCert]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jws_certificates_configuration.get_all_dfsp_jws_certs()
        """
        _response = self._raw_client.get_all_dfsp_jws_certs(request_options=request_options)
        return _response.data

    def get_dfsp_jws_certs(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jws_certificates_configuration.get_dfsp_jws_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_jws_certs(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_jws_certs(
        self,
        dfsp_id: str,
        *,
        public_key: str,
        created_at: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        public_key : str
            PEM-encoded JWS public key

        created_at : typing.Optional[float]
            Creation timestamp in unix time format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jws_certificates_configuration.create_dfsp_jws_certs(
            dfsp_id="dfspId",
            public_key="publicKey",
        )
        """
        _response = self._raw_client.create_dfsp_jws_certs(
            dfsp_id, public_key=public_key, created_at=created_at, request_options=request_options
        )
        return _response.data

    def delete_dfsp_jws_certs(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
        client.jws_certificates_configuration.delete_dfsp_jws_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.delete_dfsp_jws_certs(dfsp_id, request_options=request_options)
        return _response.data


class AsyncJwsCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJwsCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJwsCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJwsCertificatesConfigurationClient
        """
        return self._raw_client

    async def get_hub_jws_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jws_certificates_configuration.get_hub_jws_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_jws_certs(request_options=request_options)
        return _response.data

    async def set_hub_jws_certs(
        self,
        *,
        public_key: str,
        created_at: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        public_key : str
            PEM-encoded JWS public key

        created_at : typing.Optional[float]
            Creation timestamp in unix time format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jws_certificates_configuration.set_hub_jws_certs(
                public_key="publicKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_hub_jws_certs(
            public_key=public_key, created_at=created_at, request_options=request_options
        )
        return _response.data

    async def rotate_hub_jws_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Triggers rotation of the Hub JWS certificate.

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
            await client.jws_certificates_configuration.rotate_hub_jws_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.rotate_hub_jws_certs(request_options=request_options)
        return _response.data

    async def get_all_dfsp_jws_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspjwsCert]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspjwsCert]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jws_certificates_configuration.get_all_dfsp_jws_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_dfsp_jws_certs(request_options=request_options)
        return _response.data

    async def get_dfsp_jws_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jws_certificates_configuration.get_dfsp_jws_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_jws_certs(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_jws_certs(
        self,
        dfsp_id: str,
        *,
        public_key: str,
        created_at: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JwsCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        public_key : str
            PEM-encoded JWS public key

        created_at : typing.Optional[float]
            Creation timestamp in unix time format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JwsCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jws_certificates_configuration.create_dfsp_jws_certs(
                dfsp_id="dfspId",
                public_key="publicKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_jws_certs(
            dfsp_id, public_key=public_key, created_at=created_at, request_options=request_options
        )
        return _response.data

    async def delete_dfsp_jws_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
            await client.jws_certificates_configuration.delete_dfsp_jws_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_jws_certs(dfsp_id, request_options=request_options)
        return _response.data
