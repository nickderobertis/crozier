

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.forbidden_error import ForbiddenError
from ..types.clerk_errors import ClerkErrors
from ..types.sign_up import SignUp
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSignUpsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def signups_update_sign_up_by_id(
        self,
        id: str,
        *,
        custom_action: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SignUp]:
        """
        Update the sign-up with the given ID

        Parameters
        ----------
        id : str
            The ID of the sign-up to update

        custom_action : typing.Optional[bool]
            Specifies whether a custom action has run for this sign-up attempt.
            This is important when your instance has been configured to require a custom action to run before converting a sign-up into a user.
            After executing any external business logic you deem necessary, you can mark the sign-up as ready-to-convert by setting `custom_action` to `true`.

        external_id : typing.Optional[str]
            The ID of the guest attempting to sign up as used in your external systems or your previous authentication solution.
            This will be copied to the resulting user when the sign-up is completed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignUp]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sign_ups/{encode_path_param(id)}",
            method="PATCH",
            json={
                "custom_action": custom_action,
                "external_id": external_id,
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
                    SignUp,
                    parse_obj_as(
                        type_=SignUp,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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


class AsyncRawSignUpsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def signups_update_sign_up_by_id(
        self,
        id: str,
        *,
        custom_action: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SignUp]:
        """
        Update the sign-up with the given ID

        Parameters
        ----------
        id : str
            The ID of the sign-up to update

        custom_action : typing.Optional[bool]
            Specifies whether a custom action has run for this sign-up attempt.
            This is important when your instance has been configured to require a custom action to run before converting a sign-up into a user.
            After executing any external business logic you deem necessary, you can mark the sign-up as ready-to-convert by setting `custom_action` to `true`.

        external_id : typing.Optional[str]
            The ID of the guest attempting to sign up as used in your external systems or your previous authentication solution.
            This will be copied to the resulting user when the sign-up is completed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignUp]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sign_ups/{encode_path_param(id)}",
            method="PATCH",
            json={
                "custom_action": custom_action,
                "external_id": external_id,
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
                    SignUp,
                    parse_obj_as(
                        type_=SignUp,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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
