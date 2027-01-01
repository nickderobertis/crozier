

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawConfidentialClient, RawConfidentialClient
from .types.get_confidential_profile_response import GetConfidentialProfileResponse
from .types.get_confidential_session_response import GetConfidentialSessionResponse
from .types.open_confidential_session_response import OpenConfidentialSessionResponse


OMIT = typing.cast(typing.Any, ...)


class ConfidentialClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfidentialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfidentialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfidentialClient
        """
        return self._raw_client

    def get_confidential_profile(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetConfidentialProfileResponse:
        """
        Returns the signed `confidential_profile` artifact for a TEE service. The profile describes the attestation platform, measurement, and encryption parameters that a requester must verify before opening a confidential session.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hash of the confidential profile artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConfidentialProfileResponse
            Signed confidential profile artifact.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.confidential.get_confidential_profile(
            artifact_hash="artifact_hash",
        )
        """
        _response = self._raw_client.get_confidential_profile(artifact_hash, request_options=request_options)
        return _response.data

    def open_confidential_session(
        self,
        *,
        profile_hash: typing.Optional[str] = OMIT,
        requester_public_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OpenConfidentialSessionResponse:
        """
        Opens a TEE session for confidential workloads. The provider generates an ephemeral key pair inside the TEE, obtains an attestation bundle, and returns the signed session artifact alongside the attestation. The requester must verify the attestation measurement matches the expected value from the profile before encrypting any input.

        Parameters
        ----------
        profile_hash : typing.Optional[str]
            Hash of the confidential profile to use for this session.

        requester_public_key : typing.Optional[str]
            Requester's ephemeral curve25519 public key (hex). The provider will encrypt session output using this key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenConfidentialSessionResponse
            Session opened. Contains profile, session artifact, and attestation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.confidential.open_confidential_session()
        """
        _response = self._raw_client.open_confidential_session(
            profile_hash=profile_hash, requester_public_key=requester_public_key, request_options=request_options
        )
        return _response.data

    def get_confidential_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetConfidentialSessionResponse:
        """
        Returns the current state of a confidential session, including the session artifact and attestation bundle. Use this to re-fetch session details if needed (e.g. after a restart).

        Parameters
        ----------
        session_id : str
            Session identifier returned by `POST /v1/provider/confidential/sessions`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConfidentialSessionResponse
            Session details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.confidential.get_confidential_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_confidential_session(session_id, request_options=request_options)
        return _response.data


class AsyncConfidentialClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfidentialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfidentialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfidentialClient
        """
        return self._raw_client

    async def get_confidential_profile(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetConfidentialProfileResponse:
        """
        Returns the signed `confidential_profile` artifact for a TEE service. The profile describes the attestation platform, measurement, and encryption parameters that a requester must verify before opening a confidential session.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hash of the confidential profile artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConfidentialProfileResponse
            Signed confidential profile artifact.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.confidential.get_confidential_profile(
                artifact_hash="artifact_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_confidential_profile(artifact_hash, request_options=request_options)
        return _response.data

    async def open_confidential_session(
        self,
        *,
        profile_hash: typing.Optional[str] = OMIT,
        requester_public_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OpenConfidentialSessionResponse:
        """
        Opens a TEE session for confidential workloads. The provider generates an ephemeral key pair inside the TEE, obtains an attestation bundle, and returns the signed session artifact alongside the attestation. The requester must verify the attestation measurement matches the expected value from the profile before encrypting any input.

        Parameters
        ----------
        profile_hash : typing.Optional[str]
            Hash of the confidential profile to use for this session.

        requester_public_key : typing.Optional[str]
            Requester's ephemeral curve25519 public key (hex). The provider will encrypt session output using this key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenConfidentialSessionResponse
            Session opened. Contains profile, session artifact, and attestation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.confidential.open_confidential_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.open_confidential_session(
            profile_hash=profile_hash, requester_public_key=requester_public_key, request_options=request_options
        )
        return _response.data

    async def get_confidential_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetConfidentialSessionResponse:
        """
        Returns the current state of a confidential session, including the session artifact and attestation bundle. Use this to re-fetch session details if needed (e.g. after a restart).

        Parameters
        ----------
        session_id : str
            Session identifier returned by `POST /v1/provider/confidential/sessions`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConfidentialSessionResponse
            Session details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.confidential.get_confidential_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_confidential_session(session_id, request_options=request_options)
        return _response.data
