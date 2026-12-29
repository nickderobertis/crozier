

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actor_token import ActorToken
from .raw_client import AsyncRawActorTokensClient, RawActorTokensClient


OMIT = typing.cast(typing.Any, ...)


class ActorTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActorTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActorTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActorTokensClient
        """
        return self._raw_client

    def actor_tokens_create_token(
        self,
        *,
        user_id: str,
        actor: typing.Dict[str, typing.Any],
        expires_in_seconds: typing.Optional[int] = OMIT,
        session_max_duration_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActorToken:
        """
        Create an actor token that can be used to impersonate the given user.
        The `actor` parameter needs to include at least a "sub" key whose value is the ID of the actor (impersonating) user.

        Parameters
        ----------
        user_id : str
            The ID of the user that can use the newly created sign in token.

        actor : typing.Dict[str, typing.Any]
            The actor payload. It needs to include a sub property which should contain the ID of the actor.
            This whole payload will be also included in the JWT session token.

        expires_in_seconds : typing.Optional[int]
            Optional parameter to specify the life duration of the actor token in seconds.
            By default, the duration is 1 hour.

        session_max_duration_in_seconds : typing.Optional[int]
            The maximum duration that the session which will be created by the generated actor token should last.
            By default, the duration of a session created via an actor token, lasts 30 minutes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActorToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actor_tokens.actor_tokens_create_token(
            user_id="user_id",
            actor={"sub": "user_2OEpKhcCN1Lat9NQ0G6puh7q5Rb"},
        )
        """
        _response = self._raw_client.actor_tokens_create_token(
            user_id=user_id,
            actor=actor,
            expires_in_seconds=expires_in_seconds,
            session_max_duration_in_seconds=session_max_duration_in_seconds,
            request_options=request_options,
        )
        return _response.data

    def actor_tokens_revoke_token(
        self, actor_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActorToken:
        """
        Revokes a pending actor token.

        Parameters
        ----------
        actor_token_id : str
            The ID of the actor token to be revoked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActorToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.actor_tokens.actor_tokens_revoke_token(
            actor_token_id="actor_token_id",
        )
        """
        _response = self._raw_client.actor_tokens_revoke_token(actor_token_id, request_options=request_options)
        return _response.data


class AsyncActorTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActorTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActorTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActorTokensClient
        """
        return self._raw_client

    async def actor_tokens_create_token(
        self,
        *,
        user_id: str,
        actor: typing.Dict[str, typing.Any],
        expires_in_seconds: typing.Optional[int] = OMIT,
        session_max_duration_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActorToken:
        """
        Create an actor token that can be used to impersonate the given user.
        The `actor` parameter needs to include at least a "sub" key whose value is the ID of the actor (impersonating) user.

        Parameters
        ----------
        user_id : str
            The ID of the user that can use the newly created sign in token.

        actor : typing.Dict[str, typing.Any]
            The actor payload. It needs to include a sub property which should contain the ID of the actor.
            This whole payload will be also included in the JWT session token.

        expires_in_seconds : typing.Optional[int]
            Optional parameter to specify the life duration of the actor token in seconds.
            By default, the duration is 1 hour.

        session_max_duration_in_seconds : typing.Optional[int]
            The maximum duration that the session which will be created by the generated actor token should last.
            By default, the duration of a session created via an actor token, lasts 30 minutes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActorToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actor_tokens.actor_tokens_create_token(
                user_id="user_id",
                actor={"sub": "user_2OEpKhcCN1Lat9NQ0G6puh7q5Rb"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.actor_tokens_create_token(
            user_id=user_id,
            actor=actor,
            expires_in_seconds=expires_in_seconds,
            session_max_duration_in_seconds=session_max_duration_in_seconds,
            request_options=request_options,
        )
        return _response.data

    async def actor_tokens_revoke_token(
        self, actor_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActorToken:
        """
        Revokes a pending actor token.

        Parameters
        ----------
        actor_token_id : str
            The ID of the actor token to be revoked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActorToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actor_tokens.actor_tokens_revoke_token(
                actor_token_id="actor_token_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.actor_tokens_revoke_token(actor_token_id, request_options=request_options)
        return _response.data
