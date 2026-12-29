

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session import Session
from ..types.sessions_create_session_token_from_template_response import SessionsCreateSessionTokenFromTemplateResponse
from ..types.sessions_list_sorted_by_creation_date_response import SessionsListSortedByCreationDateResponse
from .raw_client import AsyncRawSessionsClient, RawSessionsClient
from .types.sessions_list_sorted_by_creation_date_request_status import SessionsListSortedByCreationDateRequestStatus


OMIT = typing.cast(typing.Any, ...)


class SessionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionsClient
        """
        return self._raw_client

    def listsortedbycreationdate(
        self,
        *,
        client_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        status: typing.Optional[SessionsListSortedByCreationDateRequestStatus] = None,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionsListSortedByCreationDateResponse:
        """
        Returns a list of all sessions.
        The sessions are returned sorted by creation date, with the newest sessions appearing first.
        **Deprecation Notice (2024-01-01):** All parameters were initially considered optional, however
        moving forward at least one of `client_id` or `user_id` parameters should be provided.

        Parameters
        ----------
        client_id : typing.Optional[str]
            List sessions for the given client

        user_id : typing.Optional[str]
            List sessions for the given user

        status : typing.Optional[SessionsListSortedByCreationDateRequestStatus]
            Filter sessions by the provided status

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionsListSortedByCreationDateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sessions.listsortedbycreationdate()
        """
        _response = self._raw_client.listsortedbycreationdate(
            client_id=client_id,
            user_id=user_id,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def getdetails(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Session:
        """
        Retrieve the details of a session

        Parameters
        ----------
        session_id : str
            The ID of the session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sessions.getdetails(
            session_id="session_id",
        )
        """
        _response = self._raw_client.getdetails(session_id, request_options=request_options)
        return _response.data

    def revokesession(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Session:
        """
        Sets the status of a session as "revoked", which is an unauthenticated state.
        In multi-session mode, a revoked session will still be returned along with its client object, however the user will need to sign in again.

        Parameters
        ----------
        session_id : str
            The ID of the session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sessions.revokesession(
            session_id="session_id",
        )
        """
        _response = self._raw_client.revokesession(session_id, request_options=request_options)
        return _response.data

    def verifysession(
        self,
        session_id: str,
        *,
        token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Returns the session if it is authenticated, otherwise returns an error.
        WARNING: This endpoint is deprecated and will be removed in future versions. We strongly recommend switching to networkless verification using short-lived session tokens,
                 which is implemented transparently in all recent SDK versions (e.g. [NodeJS SDK](https://clerk.com/docs/backend-requests/handling/nodejs#clerk-express-require-auth)).
                 For more details on how networkless verification works, refer to our [Session Tokens documentation](https://clerk.com/docs/backend-requests/resources/session-tokens).

        Parameters
        ----------
        session_id : str
            The ID of the session

        token : typing.Optional[str]
            The JWT that is sent via the `__session` cookie from your frontend.
            Note: this JWT must be associated with the supplied session ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sessions.verifysession(
            session_id="session_id",
        )
        """
        _response = self._raw_client.verifysession(session_id, token=token, request_options=request_options)
        return _response.data

    def createsessiontokenfromtemplate(
        self, session_id: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionsCreateSessionTokenFromTemplateResponse:
        """
        Creates a JSON Web Token(JWT) based on a session and a JWT Template name defined for your instance

        Parameters
        ----------
        session_id : str
            The ID of the session

        template_name : str
            The name of the JWT Template defined in your instance (e.g. `custom_hasura`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionsCreateSessionTokenFromTemplateResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sessions.createsessiontokenfromtemplate(
            session_id="session_id",
            template_name="template_name",
        )
        """
        _response = self._raw_client.createsessiontokenfromtemplate(
            session_id, template_name, request_options=request_options
        )
        return _response.data


class AsyncSessionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionsClient
        """
        return self._raw_client

    async def listsortedbycreationdate(
        self,
        *,
        client_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        status: typing.Optional[SessionsListSortedByCreationDateRequestStatus] = None,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionsListSortedByCreationDateResponse:
        """
        Returns a list of all sessions.
        The sessions are returned sorted by creation date, with the newest sessions appearing first.
        **Deprecation Notice (2024-01-01):** All parameters were initially considered optional, however
        moving forward at least one of `client_id` or `user_id` parameters should be provided.

        Parameters
        ----------
        client_id : typing.Optional[str]
            List sessions for the given client

        user_id : typing.Optional[str]
            List sessions for the given user

        status : typing.Optional[SessionsListSortedByCreationDateRequestStatus]
            Filter sessions by the provided status

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionsListSortedByCreationDateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.listsortedbycreationdate()


        asyncio.run(main())
        """
        _response = await self._raw_client.listsortedbycreationdate(
            client_id=client_id,
            user_id=user_id,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def getdetails(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Session:
        """
        Retrieve the details of a session

        Parameters
        ----------
        session_id : str
            The ID of the session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.getdetails(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getdetails(session_id, request_options=request_options)
        return _response.data

    async def revokesession(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Session:
        """
        Sets the status of a session as "revoked", which is an unauthenticated state.
        In multi-session mode, a revoked session will still be returned along with its client object, however the user will need to sign in again.

        Parameters
        ----------
        session_id : str
            The ID of the session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.revokesession(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revokesession(session_id, request_options=request_options)
        return _response.data

    async def verifysession(
        self,
        session_id: str,
        *,
        token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Returns the session if it is authenticated, otherwise returns an error.
        WARNING: This endpoint is deprecated and will be removed in future versions. We strongly recommend switching to networkless verification using short-lived session tokens,
                 which is implemented transparently in all recent SDK versions (e.g. [NodeJS SDK](https://clerk.com/docs/backend-requests/handling/nodejs#clerk-express-require-auth)).
                 For more details on how networkless verification works, refer to our [Session Tokens documentation](https://clerk.com/docs/backend-requests/resources/session-tokens).

        Parameters
        ----------
        session_id : str
            The ID of the session

        token : typing.Optional[str]
            The JWT that is sent via the `__session` cookie from your frontend.
            Note: this JWT must be associated with the supplied session ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.verifysession(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verifysession(session_id, token=token, request_options=request_options)
        return _response.data

    async def createsessiontokenfromtemplate(
        self, session_id: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionsCreateSessionTokenFromTemplateResponse:
        """
        Creates a JSON Web Token(JWT) based on a session and a JWT Template name defined for your instance

        Parameters
        ----------
        session_id : str
            The ID of the session

        template_name : str
            The name of the JWT Template defined in your instance (e.g. `custom_hasura`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionsCreateSessionTokenFromTemplateResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.createsessiontokenfromtemplate(
                session_id="session_id",
                template_name="template_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createsessiontokenfromtemplate(
            session_id, template_name, request_options=request_options
        )
        return _response.data
