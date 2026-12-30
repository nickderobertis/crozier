

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.referral_v1get_my_referral_code_response import ReferralV1GetMyReferralCodeResponse
from ..types.referral_v1get_my_referral_stats_response import ReferralV1GetMyReferralStatsResponse
from .raw_client import AsyncRawReferralserviceClient, RawReferralserviceClient


OMIT = typing.cast(typing.Any, ...)


class ReferralserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReferralserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReferralserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReferralserviceClient
        """
        return self._raw_client

    def getmyreferralcode(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralV1GetMyReferralCodeResponse:
        """
        Get the current player's referral code, generating one on first call.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReferralV1GetMyReferralCodeResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.referralservice.getmyreferralcode()
        """
        _response = self._raw_client.getmyreferralcode(request_options=request_options)
        return _response.data

    def getmyreferralstats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralV1GetMyReferralStatsResponse:
        """
        Get referral stats for the current player (how many people they referred, coins earned).

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReferralV1GetMyReferralStatsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.referralservice.getmyreferralstats()
        """
        _response = self._raw_client.getmyreferralstats(request_options=request_options)
        return _response.data

    def usereferralcode(
        self, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> GoogleProtobufEmpty:
        """
        Apply a referral code to the current player.

         Called once after first login; the frontend extracts the code from a ?ref= URL parameter.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - NOT_FOUND (404): code does not exist
           - FAILED_PRECONDITION (409): code already used by this player, or attempting to use own code
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.referralservice.usereferralcode()
        """
        _response = self._raw_client.usereferralcode(code=code, request_options=request_options)
        return _response.data


class AsyncReferralserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReferralserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReferralserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReferralserviceClient
        """
        return self._raw_client

    async def getmyreferralcode(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralV1GetMyReferralCodeResponse:
        """
        Get the current player's referral code, generating one on first call.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReferralV1GetMyReferralCodeResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.referralservice.getmyreferralcode()


        asyncio.run(main())
        """
        _response = await self._raw_client.getmyreferralcode(request_options=request_options)
        return _response.data

    async def getmyreferralstats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralV1GetMyReferralStatsResponse:
        """
        Get referral stats for the current player (how many people they referred, coins earned).

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReferralV1GetMyReferralStatsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.referralservice.getmyreferralstats()


        asyncio.run(main())
        """
        _response = await self._raw_client.getmyreferralstats(request_options=request_options)
        return _response.data

    async def usereferralcode(
        self, *, code: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> GoogleProtobufEmpty:
        """
        Apply a referral code to the current player.

         Called once after first login; the frontend extracts the code from a ?ref= URL parameter.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - NOT_FOUND (404): code does not exist
           - FAILED_PRECONDITION (409): code already used by this player, or attempting to use own code
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.referralservice.usereferralcode()


        asyncio.run(main())
        """
        _response = await self._raw_client.usereferralcode(code=code, request_options=request_options)
        return _response.data
