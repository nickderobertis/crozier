

import datetime as dt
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
from ..errors.gone_error import GoneError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.null_data_response import NullDataResponse
from ..types.public_share_response import PublicShareResponse
from ..types.share_link_list_response import ShareLinkListResponse
from ..types.share_link_response import ShareLinkResponse
from ..types.shared_document_ids_response import SharedDocumentIdsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSharesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_share_link(
        self,
        *,
        document_id: str,
        snapshot: typing.Dict[str, typing.Any],
        password: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        no_expiry: typing.Optional[bool] = OMIT,
        update_slug: typing.Optional[bool] = OMIT,
        remove_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ShareLinkResponse]:
        """
        Creates (or replaces, if one already exists for this document) a public share link for a
        document. Optionally password-protected — passwords are scrypt-hashed and never returned in
        any response — and optionally set to expire.

        The caller **must have claimed a username first**, since it forms the public URL
        (`/{username}/{slug}`); without one the request fails with `400`. Requires the
        `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        snapshot : typing.Dict[str, typing.Any]
            Static content snapshot captured at share time.

        password : typing.Optional[str]
            When provided, the link is scrypt-hashed and requires this password to view.

        expires_at : typing.Optional[dt.datetime]

        no_expiry : typing.Optional[bool]

        update_slug : typing.Optional[bool]
            Regenerate the public slug instead of reusing the existing one (if a link already exists for this document).

        remove_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShareLinkResponse]
            Share link created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/shares",
            method="POST",
            json={
                "documentId": document_id,
                "snapshot": snapshot,
                "password": password,
                "expiresAt": expires_at,
                "noExpiry": no_expiry,
                "updateSlug": update_slug,
                "removePassword": remove_password,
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
                    ShareLinkResponse,
                    parse_obj_as(
                        type_=ShareLinkResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def list_shared_document_ids(
        self, *, ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SharedDocumentIdsResponse]:
        """
        Given a comma-separated list of document IDs, returns which of them currently have an active (non-expired) share link. Useful for badging a document list in the UI.

        Parameters
        ----------
        ids : typing.Optional[str]
            Comma-separated document IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedDocumentIdsResponse]
            Shared document ids fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/shares/documents/shared-ids",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedDocumentIdsResponse,
                    parse_obj_as(
                        type_=SharedDocumentIdsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def list_share_links_for_document(
        self,
        document_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ShareLinkListResponse]:
        """
        Returns the (at most one) share link for a document, offset-paginated for shape consistency with other list endpoints.

        Parameters
        ----------
        document_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShareLinkListResponse]
            Share links fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/shares/documents/{encode_path_param(document_id)}",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShareLinkListResponse,
                    parse_obj_as(
                        type_=ShareLinkListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def revoke_share_link(
        self, document_id: str, share_link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NullDataResponse]:
        """
        Deletes the share link, immediately breaking its public URL. `data` is `null` on success.
        Requires the `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        share_link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NullDataResponse]
            Share link revoked successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/shares/documents/{encode_path_param(document_id)}/links/{encode_path_param(share_link_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def get_public_share_link(
        self, username: str, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PublicShareResponse]:
        """
        Returns the shared document's title and snapshot, unless the link is password-protected — in
        which case only `passwordRequired: true` is returned and the caller must call
        `POST /shares/public/{username}/{slug}/verify` with the password.

        No user session is required, but the request is still gated: it must carry an API key, or
        originate from a whitelisted first-party origin. A bare request from an unrecognised origin
        is rejected with `401`.

        Parameters
        ----------
        username : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublicShareResponse]
            Shared document fetched successfully (or password required)
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/shares/public/{encode_path_param(username)}/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicShareResponse,
                    parse_obj_as(
                        type_=PublicShareResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def verify_public_share_link_password(
        self, username: str, slug: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PublicShareResponse]:
        """
        Verifies a password-protected share link's password using a timing-safe comparison against
        the stored scrypt hash, and returns the full snapshot on success.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin, same as the read endpoint.

        **Rate limited to 3 attempts per 5 minutes per IP** — considerably tighter than the rest of
        the API, to make these links impractical to brute-force.

        Parameters
        ----------
        username : str

        slug : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublicShareResponse]
            Shared document unlocked successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/shares/public/{encode_path_param(username)}/{encode_path_param(slug)}/verify",
            method="POST",
            json={
                "password": password,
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
                    PublicShareResponse,
                    parse_obj_as(
                        type_=PublicShareResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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


class AsyncRawSharesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_share_link(
        self,
        *,
        document_id: str,
        snapshot: typing.Dict[str, typing.Any],
        password: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        no_expiry: typing.Optional[bool] = OMIT,
        update_slug: typing.Optional[bool] = OMIT,
        remove_password: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ShareLinkResponse]:
        """
        Creates (or replaces, if one already exists for this document) a public share link for a
        document. Optionally password-protected — passwords are scrypt-hashed and never returned in
        any response — and optionally set to expire.

        The caller **must have claimed a username first**, since it forms the public URL
        (`/{username}/{slug}`); without one the request fails with `400`. Requires the
        `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        snapshot : typing.Dict[str, typing.Any]
            Static content snapshot captured at share time.

        password : typing.Optional[str]
            When provided, the link is scrypt-hashed and requires this password to view.

        expires_at : typing.Optional[dt.datetime]

        no_expiry : typing.Optional[bool]

        update_slug : typing.Optional[bool]
            Regenerate the public slug instead of reusing the existing one (if a link already exists for this document).

        remove_password : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShareLinkResponse]
            Share link created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/shares",
            method="POST",
            json={
                "documentId": document_id,
                "snapshot": snapshot,
                "password": password,
                "expiresAt": expires_at,
                "noExpiry": no_expiry,
                "updateSlug": update_slug,
                "removePassword": remove_password,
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
                    ShareLinkResponse,
                    parse_obj_as(
                        type_=ShareLinkResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def list_shared_document_ids(
        self, *, ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SharedDocumentIdsResponse]:
        """
        Given a comma-separated list of document IDs, returns which of them currently have an active (non-expired) share link. Useful for badging a document list in the UI.

        Parameters
        ----------
        ids : typing.Optional[str]
            Comma-separated document IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedDocumentIdsResponse]
            Shared document ids fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/shares/documents/shared-ids",
            method="GET",
            params={
                "ids": ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedDocumentIdsResponse,
                    parse_obj_as(
                        type_=SharedDocumentIdsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def list_share_links_for_document(
        self,
        document_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ShareLinkListResponse]:
        """
        Returns the (at most one) share link for a document, offset-paginated for shape consistency with other list endpoints.

        Parameters
        ----------
        document_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShareLinkListResponse]
            Share links fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/shares/documents/{encode_path_param(document_id)}",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShareLinkListResponse,
                    parse_obj_as(
                        type_=ShareLinkListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def revoke_share_link(
        self, document_id: str, share_link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NullDataResponse]:
        """
        Deletes the share link, immediately breaking its public URL. `data` is `null` on success.
        Requires the `resume:write` scope when called with an API key.

        Parameters
        ----------
        document_id : str

        share_link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NullDataResponse]
            Share link revoked successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/shares/documents/{encode_path_param(document_id)}/links/{encode_path_param(share_link_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def get_public_share_link(
        self, username: str, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PublicShareResponse]:
        """
        Returns the shared document's title and snapshot, unless the link is password-protected — in
        which case only `passwordRequired: true` is returned and the caller must call
        `POST /shares/public/{username}/{slug}/verify` with the password.

        No user session is required, but the request is still gated: it must carry an API key, or
        originate from a whitelisted first-party origin. A bare request from an unrecognised origin
        is rejected with `401`.

        Parameters
        ----------
        username : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublicShareResponse]
            Shared document fetched successfully (or password required)
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/shares/public/{encode_path_param(username)}/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicShareResponse,
                    parse_obj_as(
                        type_=PublicShareResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def verify_public_share_link_password(
        self, username: str, slug: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PublicShareResponse]:
        """
        Verifies a password-protected share link's password using a timing-safe comparison against
        the stored scrypt hash, and returns the full snapshot on success.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin, same as the read endpoint.

        **Rate limited to 3 attempts per 5 minutes per IP** — considerably tighter than the rest of
        the API, to make these links impractical to brute-force.

        Parameters
        ----------
        username : str

        slug : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublicShareResponse]
            Shared document unlocked successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/shares/public/{encode_path_param(username)}/{encode_path_param(slug)}/verify",
            method="POST",
            json={
                "password": password,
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
                    PublicShareResponse,
                    parse_obj_as(
                        type_=PublicShareResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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
