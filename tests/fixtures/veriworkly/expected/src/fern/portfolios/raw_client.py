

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
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.null_data_response import NullDataResponse
from ..types.portfolio_analytics_response import PortfolioAnalyticsResponse
from ..types.portfolio_draft_response import PortfolioDraftResponse
from ..types.portfolio_me_response import PortfolioMeResponse
from ..types.portfolio_preview_response import PortfolioPreviewResponse
from ..types.portfolio_public_list_response import PortfolioPublicListResponse
from ..types.portfolio_public_response import PortfolioPublicResponse
from ..types.portfolio_publish_response import PortfolioPublishResponse
from ..types.portfolio_subdomain_availability_response import PortfolioSubdomainAvailabilityResponse
from ..types.portfolio_unpublish_response import PortfolioUnpublishResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPortfoliosClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_public_portfolios(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortfolioPublicListResponse]:
        """
        Lists the subdomains of every portfolio currently in `LIVE` or `GRACE` status, most recently
        updated first. Returns subdomain and timestamp only — no portfolio content.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`. Cached for 5 minutes.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioPublicListResponse]
            Portfolios fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/public",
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
                    PortfolioPublicListResponse,
                    parse_obj_as(
                        type_=PortfolioPublicListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_public_portfolio(
        self, subdomain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioPublicResponse]:
        """
        Returns the published snapshot for a live portfolio subdomain.

        Returns `404` for a suspended portfolio, or one whose grace period has just expired — that
        lookup also flips the record to `SUSPENDED` as a side effect. Cached for up to 10 minutes,
        shortened to the remaining grace window for portfolios in `GRACE`.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioPublicResponse]
            Portfolio fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/public/{encode_path_param(subdomain)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioPublicResponse,
                    parse_obj_as(
                        type_=PortfolioPublicResponse,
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

    def record_portfolio_view(
        self,
        subdomain: str,
        *,
        referrer: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NullDataResponse]:
        """
        Records an analytics view for a published portfolio. Responds `202 Accepted` with
        `data: null` — the count is not persisted synchronously.

        Views are buffered in Redis, deduplicated per viewer IP for 30 minutes, and flushed to
        Postgres by a scheduled job. A repeat view inside that window is accepted and silently
        dropped, so a `202` does not guarantee the count increased.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        referrer : typing.Optional[str]
            Full referring URL. Only its hostname is stored, lowercased and truncated to 255
            characters; an unparseable value is recorded as an empty host.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NullDataResponse]
            View accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/public/{encode_path_param(subdomain)}/view",
            method="POST",
            json={
                "referrer": referrer,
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
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_my_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioMeResponse]:
        """
        Returns the caller's current portfolio draft document (if any), publication status, and
        billing summary in one call. Session-authenticated only — this route does not accept an API
        key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioMeResponse]
            Portfolio state fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioMeResponse,
                    parse_obj_as(
                        type_=PortfolioMeResponse,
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

    def save_portfolio_draft(
        self,
        *,
        subdomain: str,
        snapshot: typing.Dict[str, typing.Any],
        document_id: typing.Optional[str] = OMIT,
        revision: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortfolioDraftResponse]:
        """
        Creates or updates the caller's single PORTFOLIO document with a new content snapshot.
        Uses optimistic concurrency via `revision` once a draft already exists. Session-authenticated
        only.

        The response is a trimmed projection of the document, not a full `Document` record.

        Parameters
        ----------
        subdomain : str

        snapshot : typing.Dict[str, typing.Any]
            Portfolio content. The draft schema is more permissive than the publish schema (empty strings allowed) so incomplete drafts can still be saved.

        document_id : typing.Optional[str]
            Omit to create (or continue) the user's single PORTFOLIO document.

        revision : typing.Optional[int]
            Required once a draft already exists, for optimistic concurrency (409 on mismatch).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioDraftResponse]
            Draft saved successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/draft",
            method="PUT",
            json={
                "documentId": document_id,
                "subdomain": subdomain,
                "revision": revision,
                "snapshot": snapshot,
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
                    PortfolioDraftResponse,
                    parse_obj_as(
                        type_=PortfolioDraftResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def check_portfolio_subdomain_availability(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioSubdomainAvailabilityResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioSubdomainAvailabilityResponse]
            Availability checked successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/subdomains/{encode_path_param(slug)}/availability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioSubdomainAvailabilityResponse,
                    parse_obj_as(
                        type_=PortfolioSubdomainAvailabilityResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_portfolio(
        self, document_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioPreviewResponse]:
        """
        Returns the caller's own portfolio draft for rendering a preview, without publishing it.
        The response is a trimmed projection of the document, not a full `Document` record — it has
        no `slug`. Session-authenticated only.

        Parameters
        ----------
        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioPreviewResponse]
            Draft fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/preview/{encode_path_param(document_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioPreviewResponse,
                    parse_obj_as(
                        type_=PortfolioPreviewResponse,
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

    def publish_portfolio(
        self,
        *,
        document_id: str,
        subdomain: str,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortfolioPublishResponse]:
        """
        Publishes the given draft revision to its chosen subdomain, making it publicly reachable.
        Premium templates (`nimbus`, `cipher`) require an active Creator Pro subscription.

        **Current-state caveat:** in production, publishing is gated behind a hardcoded
        `ADMIN_EMAIL` check independent of plan tier (`isAdminUser`) — regular users can save drafts,
        preview, and manage everything except actually flipping a portfolio live. This is a
        temporary rollout restriction, not a permanent product limitation. Only administrators can
        exercise this endpoint end-to-end in production today; it is unrestricted in development.

        Parameters
        ----------
        document_id : str

        subdomain : str

        revision : int
            Must match the draft's current revision (save the latest draft first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioPublishResponse]
            Portfolio published successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/publish",
            method="POST",
            json={
                "documentId": document_id,
                "subdomain": subdomain,
                "revision": revision,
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
                    PortfolioPublishResponse,
                    parse_obj_as(
                        type_=PortfolioPublishResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def unpublish_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioUnpublishResponse]:
        """
        Takes a published portfolio offline — status becomes `SUSPENDED` with reason
        `user_unpublished`, and the underlying document reverts to `PRIVATE` visibility. The document
        itself is not deleted, so the portfolio can be republished later.

        Idempotent: if the caller has never published, the call still succeeds and returns
        `data: null`. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioUnpublishResponse]
            Portfolio unpublished successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioUnpublishResponse,
                    parse_obj_as(
                        type_=PortfolioUnpublishResponse,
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

    def get_portfolio_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PortfolioAnalyticsResponse]:
        """
        Views for the last 30 days plus top referrer hosts. Returns all-zero data if the caller has never published.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioAnalyticsResponse]
            Analytics fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/analytics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioAnalyticsResponse,
                    parse_obj_as(
                        type_=PortfolioAnalyticsResponse,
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


class AsyncRawPortfoliosClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_public_portfolios(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortfolioPublicListResponse]:
        """
        Lists the subdomains of every portfolio currently in `LIVE` or `GRACE` status, most recently
        updated first. Returns subdomain and timestamp only — no portfolio content.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`. Cached for 5 minutes.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioPublicListResponse]
            Portfolios fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/public",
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
                    PortfolioPublicListResponse,
                    parse_obj_as(
                        type_=PortfolioPublicListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_public_portfolio(
        self, subdomain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioPublicResponse]:
        """
        Returns the published snapshot for a live portfolio subdomain.

        Returns `404` for a suspended portfolio, or one whose grace period has just expired — that
        lookup also flips the record to `SUSPENDED` as a side effect. Cached for up to 10 minutes,
        shortened to the remaining grace window for portfolios in `GRACE`.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioPublicResponse]
            Portfolio fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/public/{encode_path_param(subdomain)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioPublicResponse,
                    parse_obj_as(
                        type_=PortfolioPublicResponse,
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

    async def record_portfolio_view(
        self,
        subdomain: str,
        *,
        referrer: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NullDataResponse]:
        """
        Records an analytics view for a published portfolio. Responds `202 Accepted` with
        `data: null` — the count is not persisted synchronously.

        Views are buffered in Redis, deduplicated per viewer IP for 30 minutes, and flushed to
        Postgres by a scheduled job. A repeat view inside that window is accepted and silently
        dropped, so a `202` does not guarantee the count increased.

        No user session is required, but the request must carry an API key or originate from a
        whitelisted first-party origin; otherwise it is rejected with `401`.

        Parameters
        ----------
        subdomain : str

        referrer : typing.Optional[str]
            Full referring URL. Only its hostname is stored, lowercased and truncated to 255
            characters; an unparseable value is recorded as an empty host.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NullDataResponse]
            View accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/public/{encode_path_param(subdomain)}/view",
            method="POST",
            json={
                "referrer": referrer,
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
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_my_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioMeResponse]:
        """
        Returns the caller's current portfolio draft document (if any), publication status, and
        billing summary in one call. Session-authenticated only — this route does not accept an API
        key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioMeResponse]
            Portfolio state fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioMeResponse,
                    parse_obj_as(
                        type_=PortfolioMeResponse,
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

    async def save_portfolio_draft(
        self,
        *,
        subdomain: str,
        snapshot: typing.Dict[str, typing.Any],
        document_id: typing.Optional[str] = OMIT,
        revision: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortfolioDraftResponse]:
        """
        Creates or updates the caller's single PORTFOLIO document with a new content snapshot.
        Uses optimistic concurrency via `revision` once a draft already exists. Session-authenticated
        only.

        The response is a trimmed projection of the document, not a full `Document` record.

        Parameters
        ----------
        subdomain : str

        snapshot : typing.Dict[str, typing.Any]
            Portfolio content. The draft schema is more permissive than the publish schema (empty strings allowed) so incomplete drafts can still be saved.

        document_id : typing.Optional[str]
            Omit to create (or continue) the user's single PORTFOLIO document.

        revision : typing.Optional[int]
            Required once a draft already exists, for optimistic concurrency (409 on mismatch).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioDraftResponse]
            Draft saved successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/draft",
            method="PUT",
            json={
                "documentId": document_id,
                "subdomain": subdomain,
                "revision": revision,
                "snapshot": snapshot,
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
                    PortfolioDraftResponse,
                    parse_obj_as(
                        type_=PortfolioDraftResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def check_portfolio_subdomain_availability(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioSubdomainAvailabilityResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioSubdomainAvailabilityResponse]
            Availability checked successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/subdomains/{encode_path_param(slug)}/availability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioSubdomainAvailabilityResponse,
                    parse_obj_as(
                        type_=PortfolioSubdomainAvailabilityResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_portfolio(
        self, document_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioPreviewResponse]:
        """
        Returns the caller's own portfolio draft for rendering a preview, without publishing it.
        The response is a trimmed projection of the document, not a full `Document` record — it has
        no `slug`. Session-authenticated only.

        Parameters
        ----------
        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioPreviewResponse]
            Draft fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/portfolios/preview/{encode_path_param(document_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioPreviewResponse,
                    parse_obj_as(
                        type_=PortfolioPreviewResponse,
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

    async def publish_portfolio(
        self,
        *,
        document_id: str,
        subdomain: str,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortfolioPublishResponse]:
        """
        Publishes the given draft revision to its chosen subdomain, making it publicly reachable.
        Premium templates (`nimbus`, `cipher`) require an active Creator Pro subscription.

        **Current-state caveat:** in production, publishing is gated behind a hardcoded
        `ADMIN_EMAIL` check independent of plan tier (`isAdminUser`) — regular users can save drafts,
        preview, and manage everything except actually flipping a portfolio live. This is a
        temporary rollout restriction, not a permanent product limitation. Only administrators can
        exercise this endpoint end-to-end in production today; it is unrestricted in development.

        Parameters
        ----------
        document_id : str

        subdomain : str

        revision : int
            Must match the draft's current revision (save the latest draft first).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioPublishResponse]
            Portfolio published successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/publish",
            method="POST",
            json={
                "documentId": document_id,
                "subdomain": subdomain,
                "revision": revision,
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
                    PortfolioPublishResponse,
                    parse_obj_as(
                        type_=PortfolioPublishResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def unpublish_portfolio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioUnpublishResponse]:
        """
        Takes a published portfolio offline — status becomes `SUSPENDED` with reason
        `user_unpublished`, and the underlying document reverts to `PRIVATE` visibility. The document
        itself is not deleted, so the portfolio can be republished later.

        Idempotent: if the caller has never published, the call still succeeds and returns
        `data: null`. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioUnpublishResponse]
            Portfolio unpublished successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioUnpublishResponse,
                    parse_obj_as(
                        type_=PortfolioUnpublishResponse,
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

    async def get_portfolio_analytics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PortfolioAnalyticsResponse]:
        """
        Views for the last 30 days plus top referrer hosts. Returns all-zero data if the caller has never published.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioAnalyticsResponse]
            Analytics fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolios/analytics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PortfolioAnalyticsResponse,
                    parse_obj_as(
                        type_=PortfolioAnalyticsResponse,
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
