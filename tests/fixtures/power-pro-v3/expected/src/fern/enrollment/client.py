

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.enrollment import Enrollment
from .raw_client import AsyncRawEnrollmentClient, RawEnrollmentClient


OMIT = typing.cast(typing.Any, ...)


class EnrollmentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEnrollmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEnrollmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEnrollmentClient
        """
        return self._raw_client

    def get_users_current_program_enrollment(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Enrollment:
        """
        Get a user's current program enrollment (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            User enrollment found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.enrollment.get_users_current_program_enrollment(
            user_id="userId",
        )
        """
        _response = self._raw_client.get_users_current_program_enrollment(user_id, request_options=request_options)
        return _response.data

    def enroll_user_in_program(
        self, user_id: str, *, program_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Enrollment:
        """
        Enroll a user in a program (owner/admin only). If already enrolled, replaces the existing enrollment.

        Parameters
        ----------
        user_id : str
            User ID

        program_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            User enrolled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.enrollment.enroll_user_in_program(
            user_id="userId",
            program_id="programId",
        )
        """
        _response = self._raw_client.enroll_user_in_program(
            user_id, program_id=program_id, request_options=request_options
        )
        return _response.data

    def unenroll_user_from_program(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Unenroll a user from their current program (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.enrollment.unenroll_user_from_program(
            user_id="userId",
        )
        """
        _response = self._raw_client.unenroll_user_from_program(user_id, request_options=request_options)
        return _response.data


class AsyncEnrollmentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEnrollmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEnrollmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEnrollmentClient
        """
        return self._raw_client

    async def get_users_current_program_enrollment(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Enrollment:
        """
        Get a user's current program enrollment (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            User enrollment found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.enrollment.get_users_current_program_enrollment(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_current_program_enrollment(
            user_id, request_options=request_options
        )
        return _response.data

    async def enroll_user_in_program(
        self, user_id: str, *, program_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Enrollment:
        """
        Enroll a user in a program (owner/admin only). If already enrolled, replaces the existing enrollment.

        Parameters
        ----------
        user_id : str
            User ID

        program_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            User enrolled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.enrollment.enroll_user_in_program(
                user_id="userId",
                program_id="programId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enroll_user_in_program(
            user_id, program_id=program_id, request_options=request_options
        )
        return _response.data

    async def unenroll_user_from_program(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Unenroll a user from their current program (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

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
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.enrollment.unenroll_user_from_program(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unenroll_user_from_program(user_id, request_options=request_options)
        return _response.data
