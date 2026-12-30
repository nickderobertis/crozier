

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.google_protobuf_timestamp import GoogleProtobufTimestamp
from ..types.mail_v1attachment import MailV1Attachment
from ..types.mail_v1claim_all_request import MailV1ClaimAllRequest
from ..types.mail_v1claim_all_response import MailV1ClaimAllResponse
from ..types.mail_v1claim_response import MailV1ClaimResponse
from ..types.mail_v1compose_kit_mail_response import MailV1ComposeKitMailResponse
from ..types.mail_v1compose_mail_response import MailV1ComposeMailResponse
from ..types.mail_v1list_mail_response import MailV1ListMailResponse
from ..types.mail_v1mark_read_response import MailV1MarkReadResponse
from ..types.mail_v1revoke_mail_response import MailV1RevokeMailResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMailserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listmail(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MailV1ListMailResponse]:
        """
        Returns targeted mails (recipient == caller) and broadcasts. State is
         derived: no claim row → UNREAD; revoked/expired computed at read.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1ListMailResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/mail",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MailV1ListMailResponse,
                    parse_obj_as(
                        type_=MailV1ListMailResponse,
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

    def claim(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MailV1ClaimResponse]:
        """
        The claimed row is written before physical delivery (VintageAPI grants by
         reading Mongo). Not claimable when the mail has no attachments, is expired,
         or was revoked before the claim.

         Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - FAILED_PRECONDITION (412): nothing to claim, expired, or revoked
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1ClaimResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:claim",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1ClaimResponse,
                    parse_obj_as(
                        type_=MailV1ClaimResponse,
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

    def markread(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MailV1MarkReadResponse]:
        """
        Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1MarkReadResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:read",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1MarkReadResponse,
                    parse_obj_as(
                        type_=MailV1MarkReadResponse,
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

    def revokemail(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MailV1RevokeMailResponse]:
        """
        Sets the revoked flag on the document (not on claims). Non-claimers lose
         access (status revoked at read); already-claimed grants are NOT rolled back.

         Errors:
           - NOT_FOUND (404): mail not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1RevokeMailResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:revoke",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1RevokeMailResponse,
                    parse_obj_as(
                        type_=MailV1RevokeMailResponse,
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

    def claimall(
        self, *, request: MailV1ClaimAllRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MailV1ClaimAllResponse]:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : MailV1ClaimAllRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1ClaimAllResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/mail:claim-all",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MailV1ClaimAllResponse,
                    parse_obj_as(
                        type_=MailV1ClaimAllResponse,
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

    def composemail(
        self,
        *,
        title: str,
        body: str,
        attachments: typing.Optional[typing.Sequence[MailV1Attachment]] = OMIT,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MailV1ComposeMailResponse]:
        """
        Broadcast creates ONE document with recipient "broadcast"; there is no
         fan-out (per-player claim rows are created lazily on read/claim). An empty
         attachments list is a pure notification. Optional idempotency_key makes the
         call retry-safe: the same key returns the same mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty title/body, or bad attachment
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        title : str

        body : str

        attachments : typing.Optional[typing.Sequence[MailV1Attachment]]

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1ComposeMailResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/mail:compose",
            method="POST",
            json={
                "title": title,
                "body": body,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments, annotation=typing.Sequence[MailV1Attachment], direction="write"
                ),
                "expires_at": expires_at,
                "idempotency_key": idempotency_key,
                "broadcast": broadcast,
                "user_id": user_id,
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
                    MailV1ComposeMailResponse,
                    parse_obj_as(
                        type_=MailV1ComposeMailResponse,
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

    def composekitmail(
        self,
        *,
        kit_id: str,
        title: str,
        body: str,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MailV1ComposeKitMailResponse]:
        """
        The kit is expanded at compose time into item attachments (game_code +
         type + quantity + attr_snapshot carried through as-is); the kit reference
         itself is never stored on the mail. A kit that was never captured is
         NOT_FOUND; a captured-but-empty kit is FAILED_PRECONDITION (an empty kit is
         treated as missing — a claimless kit-mail is never created). Optional
         idempotency_key makes the call retry-safe: the same key returns the same
         mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty kit_id/title/body
           - NOT_FOUND (404): kit was never captured
           - FAILED_PRECONDITION (412): kit is empty (nothing to grant)
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_id : str
            Code of a captured kit; expanded into item attachments at compose time.

        title : str

        body : str

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MailV1ComposeKitMailResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/mail:compose-kit",
            method="POST",
            json={
                "kit_id": kit_id,
                "title": title,
                "body": body,
                "expires_at": expires_at,
                "idempotency_key": idempotency_key,
                "broadcast": broadcast,
                "user_id": user_id,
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
                    MailV1ComposeKitMailResponse,
                    parse_obj_as(
                        type_=MailV1ComposeKitMailResponse,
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


class AsyncRawMailserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listmail(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MailV1ListMailResponse]:
        """
        Returns targeted mails (recipient == caller) and broadcasts. State is
         derived: no claim row → UNREAD; revoked/expired computed at read.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1ListMailResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/mail",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MailV1ListMailResponse,
                    parse_obj_as(
                        type_=MailV1ListMailResponse,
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

    async def claim(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MailV1ClaimResponse]:
        """
        The claimed row is written before physical delivery (VintageAPI grants by
         reading Mongo). Not claimable when the mail has no attachments, is expired,
         or was revoked before the claim.

         Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - FAILED_PRECONDITION (412): nothing to claim, expired, or revoked
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1ClaimResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:claim",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1ClaimResponse,
                    parse_obj_as(
                        type_=MailV1ClaimResponse,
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

    async def markread(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MailV1MarkReadResponse]:
        """
        Errors:
           - NOT_FOUND (404): mail does not exist or is not addressed to the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1MarkReadResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:read",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1MarkReadResponse,
                    parse_obj_as(
                        type_=MailV1MarkReadResponse,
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

    async def revokemail(
        self, mail_id_path_param: str, *, mail_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MailV1RevokeMailResponse]:
        """
        Sets the revoked flag on the document (not on claims). Non-claimers lose
         access (status revoked at read); already-claimed grants are NOT rolled back.

         Errors:
           - NOT_FOUND (404): mail not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        mail_id_path_param : str

        mail_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1RevokeMailResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/mail/{encode_path_param(mail_id_path_param)}:revoke",
            method="POST",
            json={
                "mail_id": mail_id,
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
                    MailV1RevokeMailResponse,
                    parse_obj_as(
                        type_=MailV1RevokeMailResponse,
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

    async def claimall(
        self, *, request: MailV1ClaimAllRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MailV1ClaimAllResponse]:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : MailV1ClaimAllRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1ClaimAllResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/mail:claim-all",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MailV1ClaimAllResponse,
                    parse_obj_as(
                        type_=MailV1ClaimAllResponse,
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

    async def composemail(
        self,
        *,
        title: str,
        body: str,
        attachments: typing.Optional[typing.Sequence[MailV1Attachment]] = OMIT,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MailV1ComposeMailResponse]:
        """
        Broadcast creates ONE document with recipient "broadcast"; there is no
         fan-out (per-player claim rows are created lazily on read/claim). An empty
         attachments list is a pure notification. Optional idempotency_key makes the
         call retry-safe: the same key returns the same mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty title/body, or bad attachment
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        title : str

        body : str

        attachments : typing.Optional[typing.Sequence[MailV1Attachment]]

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1ComposeMailResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/mail:compose",
            method="POST",
            json={
                "title": title,
                "body": body,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments, annotation=typing.Sequence[MailV1Attachment], direction="write"
                ),
                "expires_at": expires_at,
                "idempotency_key": idempotency_key,
                "broadcast": broadcast,
                "user_id": user_id,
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
                    MailV1ComposeMailResponse,
                    parse_obj_as(
                        type_=MailV1ComposeMailResponse,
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

    async def composekitmail(
        self,
        *,
        kit_id: str,
        title: str,
        body: str,
        expires_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        broadcast: typing.Optional[bool] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MailV1ComposeKitMailResponse]:
        """
        The kit is expanded at compose time into item attachments (game_code +
         type + quantity + attr_snapshot carried through as-is); the kit reference
         itself is never stored on the mail. A kit that was never captured is
         NOT_FOUND; a captured-but-empty kit is FAILED_PRECONDITION (an empty kit is
         treated as missing — a claimless kit-mail is never created). Optional
         idempotency_key makes the call retry-safe: the same key returns the same
         mail.

         Errors:
           - INVALID_ARGUMENT (400): missing recipient, empty kit_id/title/body
           - NOT_FOUND (404): kit was never captured
           - FAILED_PRECONDITION (412): kit is empty (nothing to grant)
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_id : str
            Code of a captured kit; expanded into item attachments at compose time.

        title : str

        body : str

        expires_at : typing.Optional[GoogleProtobufTimestamp]
            nil = never expires; if set, must be in the future.
            timestamp.gt_now = true

        idempotency_key : typing.Optional[str]
            Optional. Repeat with the same key to get the same mail; empty = always new.

        broadcast : typing.Optional[bool]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MailV1ComposeKitMailResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/mail:compose-kit",
            method="POST",
            json={
                "kit_id": kit_id,
                "title": title,
                "body": body,
                "expires_at": expires_at,
                "idempotency_key": idempotency_key,
                "broadcast": broadcast,
                "user_id": user_id,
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
                    MailV1ComposeKitMailResponse,
                    parse_obj_as(
                        type_=MailV1ComposeKitMailResponse,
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
