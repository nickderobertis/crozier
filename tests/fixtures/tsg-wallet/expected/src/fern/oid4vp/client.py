

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credential_query import CredentialQuery
from ..types.credential_set_query import CredentialSetQuery
from ..types.vp_token import VpToken
from .raw_client import AsyncRawOid4VpClient, RawOid4VpClient


OMIT = typing.cast(typing.Any, ...)


class Oid4VpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOid4VpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOid4VpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOid4VpClient
        """
        return self._raw_client

    def oid4vp_verifier_controller_get_authorization_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Get the Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.oid4vp.oid4vp_verifier_controller_get_authorization_request(
            id="id",
        )
        """
        _response = self._raw_client.oid4vp_verifier_controller_get_authorization_request(
            id, request_options=request_options
        )
        return _response.data

    def oid4vp_verifier_controller_status(
        self, *, vp_token: VpToken, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Submit an Authorization Response according to the OID4VP 1.0 specification using form-urlencoded format.

        Parameters
        ----------
        vp_token : VpToken
            VP Token with credential ID to presentations mapping

        state : str
            State parameter from the authorization request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, VpToken

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oid4vp.oid4vp_verifier_controller_status(
            vp_token=VpToken(),
            state="state123",
        )
        """
        _response = self._raw_client.oid4vp_verifier_controller_status(
            vp_token=vp_token, state=state, request_options=request_options
        )
        return _response.data

    def oid4vp_verifier_management_controller_create(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Add an Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import CredentialMeta, CredentialQuery, CredentialQueryFormat, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oid4vp.oid4vp_verifier_management_controller_create(
            credentials=[
                CredentialQuery(
                    id="identity_credential",
                    format=CredentialQueryFormat.JWT_VC_JSON,
                    meta=CredentialMeta(),
                )
            ],
        )
        """
        _response = self._raw_client.oid4vp_verifier_management_controller_create(
            credentials=credentials, credential_sets=credential_sets, request_options=request_options
        )
        return _response.data

    def oid4vp_verifier_management_controller_create_public(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Add an Authorization Request according to the OID4VP specification, allowed for unauthenticated requests.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import CredentialMeta, CredentialQuery, CredentialQueryFormat, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.oid4vp.oid4vp_verifier_management_controller_create_public(
            credentials=[
                CredentialQuery(
                    id="identity_credential",
                    format=CredentialQueryFormat.JWT_VC_JSON,
                    meta=CredentialMeta(),
                )
            ],
        )
        """
        _response = self._raw_client.oid4vp_verifier_management_controller_create_public(
            credentials=credentials, credential_sets=credential_sets, request_options=request_options
        )
        return _response.data


class AsyncOid4VpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOid4VpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOid4VpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOid4VpClient
        """
        return self._raw_client

    async def oid4vp_verifier_controller_get_authorization_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Get the Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oid4vp.oid4vp_verifier_controller_get_authorization_request(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vp_verifier_controller_get_authorization_request(
            id, request_options=request_options
        )
        return _response.data

    async def oid4vp_verifier_controller_status(
        self, *, vp_token: VpToken, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Submit an Authorization Response according to the OID4VP 1.0 specification using form-urlencoded format.

        Parameters
        ----------
        vp_token : VpToken
            VP Token with credential ID to presentations mapping

        state : str
            State parameter from the authorization request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VpToken

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oid4vp.oid4vp_verifier_controller_status(
                vp_token=VpToken(),
                state="state123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vp_verifier_controller_status(
            vp_token=vp_token, state=state, request_options=request_options
        )
        return _response.data

    async def oid4vp_verifier_management_controller_create(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Add an Authorization Request according to the OID4VP specification.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            CredentialMeta,
            CredentialQuery,
            CredentialQueryFormat,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oid4vp.oid4vp_verifier_management_controller_create(
                credentials=[
                    CredentialQuery(
                        id="identity_credential",
                        format=CredentialQueryFormat.JWT_VC_JSON,
                        meta=CredentialMeta(),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vp_verifier_management_controller_create(
            credentials=credentials, credential_sets=credential_sets, request_options=request_options
        )
        return _response.data

    async def oid4vp_verifier_management_controller_create_public(
        self,
        *,
        credentials: typing.Sequence[CredentialQuery],
        credential_sets: typing.Optional[typing.Sequence[CredentialSetQuery]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Add an Authorization Request according to the OID4VP specification, allowed for unauthenticated requests.

        Parameters
        ----------
        credentials : typing.Sequence[CredentialQuery]
            Array of credential queries

        credential_sets : typing.Optional[typing.Sequence[CredentialSetQuery]]
            Optional credential set constraints

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            CredentialMeta,
            CredentialQuery,
            CredentialQueryFormat,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.oid4vp.oid4vp_verifier_management_controller_create_public(
                credentials=[
                    CredentialQuery(
                        id="identity_credential",
                        format=CredentialQueryFormat.JWT_VC_JSON,
                        meta=CredentialMeta(),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vp_verifier_management_controller_create_public(
            credentials=credentials, credential_sets=credential_sets, request_options=request_options
        )
        return _response.data
