

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_verification_response import AddVerificationResponse
from ..types.get_all_verifications_response import GetAllVerificationsResponse
from .raw_client import AsyncRawVerificationsClient, RawVerificationsClient
from .types.add_verification_request import AddVerificationRequest
from .types.verify_request_body import VerifyRequestBody


OMIT = typing.cast(typing.Any, ...)


class VerificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVerificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVerificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVerificationsClient
        """
        return self._raw_client

    def get_all_verifications(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllVerificationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllVerificationsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.verifications.get_all_verifications()
        """
        _response = self._raw_client.get_all_verifications(request_options=request_options)
        return _response.data

    def add_verification(
        self, *, request: AddVerificationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AddVerificationResponse:
        """
        Parameters
        ----------
        request : AddVerificationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddVerificationResponse
            Successful operation

        Examples
        --------
        from fern.verifications import AddVerificationRequest_Email

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.verifications.add_verification(
            request=AddVerificationRequest_Email(
                email="email",
            ),
        )
        """
        _response = self._raw_client.add_verification(request=request, request_options=request_options)
        return _response.data

    def verify(
        self, verification: str, *, request: VerifyRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        verification : str
            ID of the verification entry

        request : VerifyRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, VerifyEmailRequest

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.verifications.verify(
            verification="verification",
            request=VerifyEmailRequest(
                email="email",
                code="code",
            ),
        )
        """
        _response = self._raw_client.verify(verification, request=request, request_options=request_options)
        return _response.data


class AsyncVerificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVerificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVerificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVerificationsClient
        """
        return self._raw_client

    async def get_all_verifications(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllVerificationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllVerificationsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.verifications.get_all_verifications()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_verifications(request_options=request_options)
        return _response.data

    async def add_verification(
        self, *, request: AddVerificationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AddVerificationResponse:
        """
        Parameters
        ----------
        request : AddVerificationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddVerificationResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern.verifications import AddVerificationRequest_Email

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.verifications.add_verification(
                request=AddVerificationRequest_Email(
                    email="email",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_verification(request=request, request_options=request_options)
        return _response.data

    async def verify(
        self, verification: str, *, request: VerifyRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        verification : str
            ID of the verification entry

        request : VerifyRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VerifyEmailRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.verifications.verify(
                verification="verification",
                request=VerifyEmailRequest(
                    email="email",
                    code="code",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify(verification, request=request, request_options=request_options)
        return _response.data
