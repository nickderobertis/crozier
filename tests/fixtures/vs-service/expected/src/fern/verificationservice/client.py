

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.verification_v1answer import VerificationV1Answer
from ..types.verification_v1approve_response import VerificationV1ApproveResponse
from ..types.verification_v1details_response import VerificationV1DetailsResponse
from ..types.verification_v1list_response import VerificationV1ListResponse
from ..types.verification_v1reject_response import VerificationV1RejectResponse
from ..types.verification_v1submit_response import VerificationV1SubmitResponse
from ..types.verification_v1verify_status_response import VerificationV1VerifyStatusResponse
from .raw_client import AsyncRawVerificationserviceClient, RawVerificationserviceClient


OMIT = typing.cast(typing.Any, ...)


class VerificationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVerificationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVerificationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVerificationserviceClient
        """
        return self._raw_client

    def verifystatusbyname(
        self, user_game_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1VerifyStatusResponse:
        """
        Get verification status for a user by in-game name.

         Errors:
           - NOT_FOUND (404): user with given game name not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_game_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1VerifyStatusResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.verifystatusbyname(
            user_game_name="user_game_name",
        )
        """
        _response = self._raw_client.verifystatusbyname(user_game_name, request_options=request_options)
        return _response.data

    def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1VerifyStatusResponse:
        """
        Get verification status for a user by ID.

         Errors:
           - NOT_FOUND (404): verification request not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1VerifyStatusResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.verificationstatus(
            user_id="user_id",
        )
        """
        _response = self._raw_client.verificationstatus(user_id, request_options=request_options)
        return _response.data

    def submit(
        self,
        *,
        user_name: str,
        user_game_name: str,
        contacts: str,
        answers: typing.Sequence[VerificationV1Answer],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationV1SubmitResponse:
        """
        Submit a verification request for the authenticated user.

         If a previous request exists and is re-submittable, it will be updated.

         Errors:
           - FAILED_PRECONDITION (400): verification is pending or already approved/verified
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_name : str

        user_game_name : str

        contacts : str

        answers : typing.Sequence[VerificationV1Answer]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1SubmitResponse
            Success

        Examples
        --------
        from fern import FernApi, VerificationV1Answer

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.submit(
            user_name="user_name",
            user_game_name="user_game_name",
            contacts="contacts",
            answers=[VerificationV1Answer()],
        )
        """
        _response = self._raw_client.submit(
            user_name=user_name,
            user_game_name=user_game_name,
            contacts=contacts,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    def details(self, *, request_options: typing.Optional[RequestOptions] = None) -> VerificationV1DetailsResponse:
        """
        Get verification details for the authenticated user.

         Possible statuses: pending, approved, rejected, verified.

         Errors:
           - NOT_FOUND (404): no verification request found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1DetailsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.details()
        """
        _response = self._raw_client.details(request_options=request_options)
        return _response.data

    def approve(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1ApproveResponse:
        """
        Approve a user's verification request. Requires admin privileges.

         Grants the "player" role to the user in SSO.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1ApproveResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.approve(
            user_id="user_id",
        )
        """
        _response = self._raw_client.approve(user_id, request_options=request_options)
        return _response.data

    def reject(
        self,
        user_id: str,
        *,
        rejection_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationV1RejectResponse:
        """
        Reject a user's verification request. Requires admin privileges.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        rejection_reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1RejectResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.reject(
            user_id="user_id",
        )
        """
        _response = self._raw_client.reject(user_id, rejection_reason=rejection_reason, request_options=request_options)
        return _response.data

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> VerificationV1ListResponse:
        """
        List all pending verification requests. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1ListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.verificationservice.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data


class AsyncVerificationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVerificationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVerificationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVerificationserviceClient
        """
        return self._raw_client

    async def verifystatusbyname(
        self, user_game_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1VerifyStatusResponse:
        """
        Get verification status for a user by in-game name.

         Errors:
           - NOT_FOUND (404): user with given game name not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_game_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1VerifyStatusResponse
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
            await client.verificationservice.verifystatusbyname(
                user_game_name="user_game_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verifystatusbyname(user_game_name, request_options=request_options)
        return _response.data

    async def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1VerifyStatusResponse:
        """
        Get verification status for a user by ID.

         Errors:
           - NOT_FOUND (404): verification request not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1VerifyStatusResponse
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
            await client.verificationservice.verificationstatus(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verificationstatus(user_id, request_options=request_options)
        return _response.data

    async def submit(
        self,
        *,
        user_name: str,
        user_game_name: str,
        contacts: str,
        answers: typing.Sequence[VerificationV1Answer],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationV1SubmitResponse:
        """
        Submit a verification request for the authenticated user.

         If a previous request exists and is re-submittable, it will be updated.

         Errors:
           - FAILED_PRECONDITION (400): verification is pending or already approved/verified
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_name : str

        user_game_name : str

        contacts : str

        answers : typing.Sequence[VerificationV1Answer]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1SubmitResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VerificationV1Answer

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.verificationservice.submit(
                user_name="user_name",
                user_game_name="user_game_name",
                contacts="contacts",
                answers=[VerificationV1Answer()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit(
            user_name=user_name,
            user_game_name=user_game_name,
            contacts=contacts,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    async def details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1DetailsResponse:
        """
        Get verification details for the authenticated user.

         Possible statuses: pending, approved, rejected, verified.

         Errors:
           - NOT_FOUND (404): no verification request found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1DetailsResponse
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
            await client.verificationservice.details()


        asyncio.run(main())
        """
        _response = await self._raw_client.details(request_options=request_options)
        return _response.data

    async def approve(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationV1ApproveResponse:
        """
        Approve a user's verification request. Requires admin privileges.

         Grants the "player" role to the user in SSO.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - ALREADY_EXISTS (409): user is already verified
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database or SSO failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1ApproveResponse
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
            await client.verificationservice.approve(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve(user_id, request_options=request_options)
        return _response.data

    async def reject(
        self,
        user_id: str,
        *,
        rejection_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationV1RejectResponse:
        """
        Reject a user's verification request. Requires admin privileges.

         Errors:
           - FAILED_PRECONDITION (400): verification is not in pending state
           - NOT_FOUND (404): verification request not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        rejection_reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1RejectResponse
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
            await client.verificationservice.reject(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject(
            user_id, rejection_reason=rejection_reason, request_options=request_options
        )
        return _response.data

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> VerificationV1ListResponse:
        """
        List all pending verification requests. Requires admin privileges.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationV1ListResponse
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
            await client.verificationservice.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data
