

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.invitation import Invitation
from ..types.invitations_list_all_non_revoked_response import InvitationsListAllNonRevokedResponse
from ..types.invitations_revoke_invitation_response import InvitationsRevokeInvitationResponse
from .types.invitations_list_all_non_revoked_request_status import InvitationsListAllNonRevokedRequestStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInvitationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listallnonrevoked(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[InvitationsListAllNonRevokedRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InvitationsListAllNonRevokedResponse]:
        """
        Returns all non-revoked invitations for your application, sorted by creation date

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[InvitationsListAllNonRevokedRequestStatus]
            Filter invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InvitationsListAllNonRevokedResponse]
            List of invitations
        """
        _response = self._client_wrapper.httpx_client.request(
            "invitations",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitationsListAllNonRevokedResponse,
                    parse_obj_as(
                        type_=InvitationsListAllNonRevokedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def createnewinvitation(
        self,
        *,
        email_address: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        ignore_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Invitation]:
        """
        Creates a new invitation for the given email address and sends the invitation email.
        Keep in mind that you cannot create an invitation if there is already one for the given email address.
        Also, trying to create an invitation for an email address that already exists in your application will result to an error.

        Parameters
        ----------
        email_address : str
            The email address the invitation will be sent to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata that will be attached to the newly created invitation.
            The value of this property should be a well-formed JSON object.
            Once the user accepts the invitation and signs up, these metadata will end up in the user's public metadata.

        redirect_url : typing.Optional[str]
            Optional URL which specifies where to redirect the user once they click the invitation link.
            This is only required if you have implemented a [custom flow](https://clerk.com/docs/authentication/invitations#custom-flow) and you're not using Clerk Hosted Pages or Clerk Components.

        notify : typing.Optional[bool]
            Optional flag which denotes whether an email invitation should be sent to the given email address.
            Defaults to true.

        ignore_existing : typing.Optional[bool]
            Whether an invitation should be created if there is already an existing invitation for this email address, or it's claimed by another user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Invitation]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "invitations",
            method="POST",
            json={
                "email_address": email_address,
                "public_metadata": public_metadata,
                "redirect_url": redirect_url,
                "notify": notify,
                "ignore_existing": ignore_existing,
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
                    Invitation,
                    parse_obj_as(
                        type_=Invitation,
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

    def revokeinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InvitationsRevokeInvitationResponse]:
        """
        Revokes the given invitation.
        Revoking an invitation will prevent the user from using the invitation link that was sent to them.
        However, it doesn't prevent the user from signing up if they follow the sign up flow.
        Only active (i.e. non-revoked) invitations can be revoked.

        Parameters
        ----------
        invitation_id : str
            The ID of the invitation to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InvitationsRevokeInvitationResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"invitations/{encode_path_param(invitation_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitationsRevokeInvitationResponse,
                    parse_obj_as(
                        type_=InvitationsRevokeInvitationResponse,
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


class AsyncRawInvitationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listallnonrevoked(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[InvitationsListAllNonRevokedRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InvitationsListAllNonRevokedResponse]:
        """
        Returns all non-revoked invitations for your application, sorted by creation date

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[InvitationsListAllNonRevokedRequestStatus]
            Filter invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InvitationsListAllNonRevokedResponse]
            List of invitations
        """
        _response = await self._client_wrapper.httpx_client.request(
            "invitations",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitationsListAllNonRevokedResponse,
                    parse_obj_as(
                        type_=InvitationsListAllNonRevokedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def createnewinvitation(
        self,
        *,
        email_address: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        ignore_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Invitation]:
        """
        Creates a new invitation for the given email address and sends the invitation email.
        Keep in mind that you cannot create an invitation if there is already one for the given email address.
        Also, trying to create an invitation for an email address that already exists in your application will result to an error.

        Parameters
        ----------
        email_address : str
            The email address the invitation will be sent to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata that will be attached to the newly created invitation.
            The value of this property should be a well-formed JSON object.
            Once the user accepts the invitation and signs up, these metadata will end up in the user's public metadata.

        redirect_url : typing.Optional[str]
            Optional URL which specifies where to redirect the user once they click the invitation link.
            This is only required if you have implemented a [custom flow](https://clerk.com/docs/authentication/invitations#custom-flow) and you're not using Clerk Hosted Pages or Clerk Components.

        notify : typing.Optional[bool]
            Optional flag which denotes whether an email invitation should be sent to the given email address.
            Defaults to true.

        ignore_existing : typing.Optional[bool]
            Whether an invitation should be created if there is already an existing invitation for this email address, or it's claimed by another user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Invitation]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "invitations",
            method="POST",
            json={
                "email_address": email_address,
                "public_metadata": public_metadata,
                "redirect_url": redirect_url,
                "notify": notify,
                "ignore_existing": ignore_existing,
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
                    Invitation,
                    parse_obj_as(
                        type_=Invitation,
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

    async def revokeinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InvitationsRevokeInvitationResponse]:
        """
        Revokes the given invitation.
        Revoking an invitation will prevent the user from using the invitation link that was sent to them.
        However, it doesn't prevent the user from signing up if they follow the sign up flow.
        Only active (i.e. non-revoked) invitations can be revoked.

        Parameters
        ----------
        invitation_id : str
            The ID of the invitation to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InvitationsRevokeInvitationResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"invitations/{encode_path_param(invitation_id)}/revoke",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitationsRevokeInvitationResponse,
                    parse_obj_as(
                        type_=InvitationsRevokeInvitationResponse,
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
