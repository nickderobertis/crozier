

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.actor_token import ActorToken
from ..types.clerk_errors import ClerkErrors
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawActorTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def actor_tokens_create_token(
        self,
        *,
        user_id: str,
        actor: typing.Dict[str, typing.Any],
        expires_in_seconds: typing.Optional[int] = OMIT,
        session_max_duration_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActorToken]:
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
        HttpResponse[ActorToken]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "actor_tokens",
            method="POST",
            json={
                "user_id": user_id,
                "actor": actor,
                "expires_in_seconds": expires_in_seconds,
                "session_max_duration_in_seconds": session_max_duration_in_seconds,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActorToken,
                    parse_obj_as(
                        type_=ActorToken,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def actor_tokens_revoke_token(
        self, actor_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActorToken]:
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
        HttpResponse[ActorToken]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"actor_tokens/{encode_path_param(actor_token_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActorToken,
                    parse_obj_as(
                        type_=ActorToken,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawActorTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def actor_tokens_create_token(
        self,
        *,
        user_id: str,
        actor: typing.Dict[str, typing.Any],
        expires_in_seconds: typing.Optional[int] = OMIT,
        session_max_duration_in_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActorToken]:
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
        AsyncHttpResponse[ActorToken]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "actor_tokens",
            method="POST",
            json={
                "user_id": user_id,
                "actor": actor,
                "expires_in_seconds": expires_in_seconds,
                "session_max_duration_in_seconds": session_max_duration_in_seconds,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActorToken,
                    parse_obj_as(
                        type_=ActorToken,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def actor_tokens_revoke_token(
        self, actor_token_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActorToken]:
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
        AsyncHttpResponse[ActorToken]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"actor_tokens/{encode_path_param(actor_token_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActorToken,
                    parse_obj_as(
                        type_=ActorToken,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
