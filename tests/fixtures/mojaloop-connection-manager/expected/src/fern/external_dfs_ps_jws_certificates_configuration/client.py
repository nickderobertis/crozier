

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dfspjws_cert import DfspjwsCert
from ..types.dfspjws_cert_input import DfspjwsCertInput
from .raw_client import (
    AsyncRawExternalDfsPsJwsCertificatesConfigurationClient,
    RawExternalDfsPsJwsCertificatesConfigurationClient,
)


OMIT = typing.cast(typing.Any, ...)


class ExternalDfsPsJwsCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExternalDfsPsJwsCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExternalDfsPsJwsCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExternalDfsPsJwsCertificatesConfigurationClient
        """
        return self._raw_client

    def create_dfsp_external_jws_certs(
        self, *, request: typing.Sequence[DfspjwsCertInput], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspjwsCert]:
        """
        TBD

        Parameters
        ----------
        request : typing.Sequence[DfspjwsCertInput]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspjwsCert]
            successful operation

        Examples
        --------
        from fern import DfspjwsCertInput, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_dfs_ps_jws_certificates_configuration.create_dfsp_external_jws_certs(
            request=[
                DfspjwsCertInput(
                    public_key="publicKey",
                )
            ],
        )
        """
        _response = self._raw_client.create_dfsp_external_jws_certs(request=request, request_options=request_options)
        return _response.data


class AsyncExternalDfsPsJwsCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExternalDfsPsJwsCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExternalDfsPsJwsCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExternalDfsPsJwsCertificatesConfigurationClient
        """
        return self._raw_client

    async def create_dfsp_external_jws_certs(
        self, *, request: typing.Sequence[DfspjwsCertInput], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspjwsCert]:
        """
        TBD

        Parameters
        ----------
        request : typing.Sequence[DfspjwsCertInput]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspjwsCert]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DfspjwsCertInput

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_dfs_ps_jws_certificates_configuration.create_dfsp_external_jws_certs(
                request=[
                    DfspjwsCertInput(
                        public_key="publicKey",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_external_jws_certs(
            request=request, request_options=request_options
        )
        return _response.data
