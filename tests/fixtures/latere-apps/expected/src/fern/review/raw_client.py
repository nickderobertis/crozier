

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.gallery_ranking import GalleryRanking
from ..types.listing_item import ListingItem
from ..types.measure_ground import MeasureGround
from ..types.measure_result import MeasureResult
from ..types.report_item import ReportItem
from .types.decide_report_request_action import DecideReportRequestAction
from .types.decide_report_request_ground import DecideReportRequestGround
from .types.decision_ground import DecisionGround
from .types.decision_outcome import DecisionOutcome
from .types.decision_reason import DecisionReason
from .types.list_listings_request_state import ListListingsRequestState
from .types.list_listings_response import ListListingsResponse
from .types.list_reports_request_state import ListReportsRequestState
from .types.list_reports_response import ListReportsResponse
from .types.lookup_app_response import LookupAppResponse
from .types.put_gallery_ranking_request_algorithm import PutGalleryRankingRequestAlgorithm
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawReviewClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_gallery_ranking(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GalleryRanking]:
        """
        The order of the gallery's items that a platform admin chose, with
        its weights, or the defaults while none was chosen: `newest`, a
        half-life of 7 days and a random share of 0.2. `updated_at` and
        `updated_by` are null until a setting is stored. It asks
        `admin.access`.

        Refusals:

        - `forbidden` (403): the caller is not the platform admin.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GalleryRanking]
            The gallery's ranking setting.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/admin/gallery/ranking",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryRanking,
                    parse_obj_as(
                        type_=GalleryRanking,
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

    def put_gallery_ranking(
        self,
        *,
        algorithm: PutGalleryRankingRequestAlgorithm,
        half_life_days: int,
        random_share: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GalleryRanking]:
        """
        A platform admin replaces the order of the gallery's items, every
        field required. `newest` orders by when a listing was first
        approved; `popular` by the visitors of the days before today, each
        day halved for every `half_life_days` it lies back, over four
        half-lives; `popular_random` gives `random_share` of the order to a
        chance drawn per app and day, the same all day. The featured picks
        lead the first page whatever the order. The next read of the
        gallery uses it. Each change emits the audit event
        `gallery.ranking_changed` with the setting before and after. It
        asks `admin.access`.

        A body that is not one JSON object of these three fields is 400.

        Refusals:

        - `invalid_request` (400): a field is missing (`reason` `required`), `algorithm` is none of the three (`unknown`), `half_life_days` is not 1 to 30 or `random_share` not 0 to 0.5 (`out_of_range`). `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        algorithm : PutGalleryRankingRequestAlgorithm

        half_life_days : int

        random_share : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GalleryRanking]
            The setting as stored.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/admin/gallery/ranking",
            method="PUT",
            json={
                "algorithm": algorithm,
                "half_life_days": half_life_days,
                "random_share": random_share,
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
                    GalleryRanking,
                    parse_obj_as(
                        type_=GalleryRanking,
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

    def list_listings(
        self,
        *,
        state: typing.Optional[ListListingsRequestState] = None,
        changed: typing.Optional[bool] = None,
        reported: typing.Optional[bool] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListListingsResponse]:
        """
        One state's listings for the review: the waiting ones oldest first,
        the listed ones with the featured picks first, the declined and
        removed ones newest decided first. Each carries the app, its owner,
        the current picture and the approved one, whether the release
        changed since approval, the open reports and the history. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.

        Parameters
        ----------
        state : typing.Optional[ListListingsRequestState]
            The state to list, `pending` by default.

        changed : typing.Optional[bool]
            `true` keeps the listed apps whose release changed since approval.

        reported : typing.Optional[bool]
            `true` keeps the apps with an open report.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Rows a page carries, 20 by default and at most 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListListingsResponse]
            One page of listings.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/admin/listings",
            method="GET",
            params={
                "state": state,
                "changed": changed,
                "reported": reported,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListListingsResponse,
                    parse_obj_as(
                        type_=ListListingsResponse,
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

    def decide_listing(
        self,
        app_id: str,
        *,
        outcome: DecisionOutcome,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecisionGround] = OMIT,
        reason: typing.Optional[DecisionReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListingItem]:
        """
        A platform admin approves, declines or removes a listing. Approve
        shows a waiting listing in the gallery and makes an app anyone with
        the link opens public; on a listed app with a waiting change it
        takes the change, and on a listed app whose release changed it marks
        the release seen. Decline needs a reason, an explanation and a
        ground, and on a waiting change keeps the approved card. Remove
        takes a listed app out of the gallery. The owner gets the statement
        of reasons through the platform, in the same transaction. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id.
        - `listing_not_found` (404): the app has no listing.
        - `app_deleting` (409): the app is being deleted.
        - `gallery_closed` (409): an approval while the gallery is not open.
        - `listing_state_conflict` (409): the listing's state does not take the outcome.

        Parameters
        ----------
        app_id : str
            The app's id or slug.

        outcome : DecisionOutcome

        explanation : typing.Optional[str]

        ground : typing.Optional[DecisionGround]

        reason : typing.Optional[DecisionReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListingItem]
            The listing after the decision.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/listings/{encode_path_param(app_id)}/decision",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "outcome": outcome,
                "reason": reason,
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
                    ListingItem,
                    parse_obj_as(
                        type_=ListingItem,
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

    def feature_listing(
        self, app_id: str, *, featured: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListingItem]:
        """
        A platform admin makes a listed app one of the gallery's picks, or
        takes it out of them. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): `featured` is missing.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id.
        - `listing_not_found` (404): the app has no listing.
        - `listing_state_conflict` (409): the listing is not listed.

        Parameters
        ----------
        app_id : str
            The app's id or slug.

        featured : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListingItem]
            The listing after the change.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/listings/{encode_path_param(app_id)}/featured",
            method="PUT",
            json={
                "featured": featured,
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
                    ListingItem,
                    parse_obj_as(
                        type_=ListingItem,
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

    def lookup_app(
        self, *, address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LookupAppResponse]:
        """
        The app an address on the apps domain serves, with its owner, its
        listing's state and its open reports, so a platform admin can pause
        a site an authority names by its address. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): the address is not on the apps domain.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app serves the address.

        Parameters
        ----------
        address : str
            The address, with or without `https://`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LookupAppResponse]
            The app.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/admin/lookup",
            method="GET",
            params={
                "address": address,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LookupAppResponse,
                    parse_obj_as(
                        type_=LookupAppResponse,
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

    def list_reports(
        self,
        *,
        state: typing.Optional[ListReportsRequestState] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListReportsResponse]:
        """
        The reports for the review: the open ones with those about harm to
        children or a threat to someone's life or safety first, then oldest
        first; the closed ones newest decided first. Each carries the
        reporter's words and contact, the app the address serves with its
        owner and listing state, the decision, the notices it caused, and
        the app's other reports. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.

        Parameters
        ----------
        state : typing.Optional[ListReportsRequestState]
            `open` by default, or `closed`.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Rows a page carries, 20 by default and at most 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListReportsResponse]
            One page of reports.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/admin/reports",
            method="GET",
            params={
                "state": state,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListReportsResponse,
                    parse_obj_as(
                        type_=ListReportsResponse,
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

    def decide_report(
        self,
        id: str,
        *,
        action: DecideReportRequestAction,
        escalated: typing.Optional[bool] = OMIT,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecideReportRequestGround] = OMIT,
        reason: typing.Optional[str] = OMIT,
        to_reporter: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReportItem]:
        """
        A platform admin decides a report: no action, the app's listing
        removed, the site paused, or the site taken down with its slug
        reserved and its last version kept unserved six months. A measure
        needs a reason, an explanation for the owner and a ground; a
        reporter who gave an email needs a line. The measure, the decision,
        the owner's statement of reasons and the reporter's notice are one
        transaction. `escalated` records that the authorities were told.
        It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it, `action` with `no_app` when the address serves no app.
        - `forbidden` (403): the caller is not the platform admin.
        - `report_not_found` (404): no report has the reference.
        - `listing_not_found` (404): a listing's removal for an app with none.
        - `app_deleting` (409): the app is being deleted.
        - `listing_state_conflict` (409): the report is decided, or the listing's state does not take the removal.

        Parameters
        ----------
        id : str
            The report's reference, `rpt_` and 26 characters.

        action : DecideReportRequestAction

        escalated : typing.Optional[bool]

        explanation : typing.Optional[str]

        ground : typing.Optional[DecideReportRequestGround]

        reason : typing.Optional[str]

        to_reporter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReportItem]
            The report after the decision.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/reports/{encode_path_param(id)}/decision",
            method="POST",
            json={
                "action": action,
                "escalated": escalated,
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
                "to_reporter": to_reporter,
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
                    ReportItem,
                    parse_obj_as(
                        type_=ReportItem,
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

    def pause_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MeasureResult]:
        """
        The platform's pause of an app, in one action, with or without a
        report: the site shows the paused page at once, its owner cannot
        resume it, and the owner gets the statement of reasons. A pause of
        an app the platform paused already changes nothing. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.
        - `app_deleting` (409): the app is being deleted.

        Parameters
        ----------
        id : str
            The app's id or slug.

        explanation : str

        ground : MeasureGround

        reason : str
            A reason of the decisions, or `removal_order`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasureResult]
            The app, and the owner's notice.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/pause",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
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
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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

    def resume_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MeasureResult]:
        """
        Lifts the platform's pause: the site serves again, or stays
        unpublished when its owner had unpublished it before the pause. An
        app the platform has not paused is answered as it is. It asks
        `admin.access`.

        Refusals:

        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.

        Parameters
        ----------
        id : str
            The app's id or slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasureResult]
            The app.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/resume",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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

    def takedown_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MeasureResult]:
        """
        Takes an app down: it stops serving at once, its slug is reserved
        for good, its listing goes, and its last version and repository are
        kept unserved for six months before they are deleted. The owner
        gets the statement of reasons. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.
        - `app_deleting` (409): the app is being deleted.

        Parameters
        ----------
        id : str
            The app's id or slug.

        explanation : str

        ground : MeasureGround

        reason : str
            A reason of the decisions, or `removal_order`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasureResult]
            The app, and the owner's notice.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/takedown",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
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
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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


class AsyncRawReviewClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_gallery_ranking(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GalleryRanking]:
        """
        The order of the gallery's items that a platform admin chose, with
        its weights, or the defaults while none was chosen: `newest`, a
        half-life of 7 days and a random share of 0.2. `updated_at` and
        `updated_by` are null until a setting is stored. It asks
        `admin.access`.

        Refusals:

        - `forbidden` (403): the caller is not the platform admin.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GalleryRanking]
            The gallery's ranking setting.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/admin/gallery/ranking",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryRanking,
                    parse_obj_as(
                        type_=GalleryRanking,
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

    async def put_gallery_ranking(
        self,
        *,
        algorithm: PutGalleryRankingRequestAlgorithm,
        half_life_days: int,
        random_share: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GalleryRanking]:
        """
        A platform admin replaces the order of the gallery's items, every
        field required. `newest` orders by when a listing was first
        approved; `popular` by the visitors of the days before today, each
        day halved for every `half_life_days` it lies back, over four
        half-lives; `popular_random` gives `random_share` of the order to a
        chance drawn per app and day, the same all day. The featured picks
        lead the first page whatever the order. The next read of the
        gallery uses it. Each change emits the audit event
        `gallery.ranking_changed` with the setting before and after. It
        asks `admin.access`.

        A body that is not one JSON object of these three fields is 400.

        Refusals:

        - `invalid_request` (400): a field is missing (`reason` `required`), `algorithm` is none of the three (`unknown`), `half_life_days` is not 1 to 30 or `random_share` not 0 to 0.5 (`out_of_range`). `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        algorithm : PutGalleryRankingRequestAlgorithm

        half_life_days : int

        random_share : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GalleryRanking]
            The setting as stored.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/admin/gallery/ranking",
            method="PUT",
            json={
                "algorithm": algorithm,
                "half_life_days": half_life_days,
                "random_share": random_share,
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
                    GalleryRanking,
                    parse_obj_as(
                        type_=GalleryRanking,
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

    async def list_listings(
        self,
        *,
        state: typing.Optional[ListListingsRequestState] = None,
        changed: typing.Optional[bool] = None,
        reported: typing.Optional[bool] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListListingsResponse]:
        """
        One state's listings for the review: the waiting ones oldest first,
        the listed ones with the featured picks first, the declined and
        removed ones newest decided first. Each carries the app, its owner,
        the current picture and the approved one, whether the release
        changed since approval, the open reports and the history. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.

        Parameters
        ----------
        state : typing.Optional[ListListingsRequestState]
            The state to list, `pending` by default.

        changed : typing.Optional[bool]
            `true` keeps the listed apps whose release changed since approval.

        reported : typing.Optional[bool]
            `true` keeps the apps with an open report.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Rows a page carries, 20 by default and at most 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListListingsResponse]
            One page of listings.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/admin/listings",
            method="GET",
            params={
                "state": state,
                "changed": changed,
                "reported": reported,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListListingsResponse,
                    parse_obj_as(
                        type_=ListListingsResponse,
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

    async def decide_listing(
        self,
        app_id: str,
        *,
        outcome: DecisionOutcome,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecisionGround] = OMIT,
        reason: typing.Optional[DecisionReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListingItem]:
        """
        A platform admin approves, declines or removes a listing. Approve
        shows a waiting listing in the gallery and makes an app anyone with
        the link opens public; on a listed app with a waiting change it
        takes the change, and on a listed app whose release changed it marks
        the release seen. Decline needs a reason, an explanation and a
        ground, and on a waiting change keeps the approved card. Remove
        takes a listed app out of the gallery. The owner gets the statement
        of reasons through the platform, in the same transaction. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id.
        - `listing_not_found` (404): the app has no listing.
        - `app_deleting` (409): the app is being deleted.
        - `gallery_closed` (409): an approval while the gallery is not open.
        - `listing_state_conflict` (409): the listing's state does not take the outcome.

        Parameters
        ----------
        app_id : str
            The app's id or slug.

        outcome : DecisionOutcome

        explanation : typing.Optional[str]

        ground : typing.Optional[DecisionGround]

        reason : typing.Optional[DecisionReason]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListingItem]
            The listing after the decision.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/listings/{encode_path_param(app_id)}/decision",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "outcome": outcome,
                "reason": reason,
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
                    ListingItem,
                    parse_obj_as(
                        type_=ListingItem,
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

    async def feature_listing(
        self, app_id: str, *, featured: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListingItem]:
        """
        A platform admin makes a listed app one of the gallery's picks, or
        takes it out of them. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): `featured` is missing.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id.
        - `listing_not_found` (404): the app has no listing.
        - `listing_state_conflict` (409): the listing is not listed.

        Parameters
        ----------
        app_id : str
            The app's id or slug.

        featured : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListingItem]
            The listing after the change.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/listings/{encode_path_param(app_id)}/featured",
            method="PUT",
            json={
                "featured": featured,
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
                    ListingItem,
                    parse_obj_as(
                        type_=ListingItem,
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

    async def lookup_app(
        self, *, address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LookupAppResponse]:
        """
        The app an address on the apps domain serves, with its owner, its
        listing's state and its open reports, so a platform admin can pause
        a site an authority names by its address. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): the address is not on the apps domain.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app serves the address.

        Parameters
        ----------
        address : str
            The address, with or without `https://`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LookupAppResponse]
            The app.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/admin/lookup",
            method="GET",
            params={
                "address": address,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LookupAppResponse,
                    parse_obj_as(
                        type_=LookupAppResponse,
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

    async def list_reports(
        self,
        *,
        state: typing.Optional[ListReportsRequestState] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListReportsResponse]:
        """
        The reports for the review: the open ones with those about harm to
        children or a threat to someone's life or safety first, then oldest
        first; the closed ones newest decided first. Each carries the
        reporter's words and contact, the app the address serves with its
        owner and listing state, the decision, the notices it caused, and
        the app's other reports. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.

        Parameters
        ----------
        state : typing.Optional[ListReportsRequestState]
            `open` by default, or `closed`.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Rows a page carries, 20 by default and at most 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListReportsResponse]
            One page of reports.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/admin/reports",
            method="GET",
            params={
                "state": state,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListReportsResponse,
                    parse_obj_as(
                        type_=ListReportsResponse,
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

    async def decide_report(
        self,
        id: str,
        *,
        action: DecideReportRequestAction,
        escalated: typing.Optional[bool] = OMIT,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecideReportRequestGround] = OMIT,
        reason: typing.Optional[str] = OMIT,
        to_reporter: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReportItem]:
        """
        A platform admin decides a report: no action, the app's listing
        removed, the site paused, or the site taken down with its slug
        reserved and its last version kept unserved six months. A measure
        needs a reason, an explanation for the owner and a ground; a
        reporter who gave an email needs a line. The measure, the decision,
        the owner's statement of reasons and the reporter's notice are one
        transaction. `escalated` records that the authorities were told.
        It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it, `action` with `no_app` when the address serves no app.
        - `forbidden` (403): the caller is not the platform admin.
        - `report_not_found` (404): no report has the reference.
        - `listing_not_found` (404): a listing's removal for an app with none.
        - `app_deleting` (409): the app is being deleted.
        - `listing_state_conflict` (409): the report is decided, or the listing's state does not take the removal.

        Parameters
        ----------
        id : str
            The report's reference, `rpt_` and 26 characters.

        action : DecideReportRequestAction

        escalated : typing.Optional[bool]

        explanation : typing.Optional[str]

        ground : typing.Optional[DecideReportRequestGround]

        reason : typing.Optional[str]

        to_reporter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReportItem]
            The report after the decision.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/reports/{encode_path_param(id)}/decision",
            method="POST",
            json={
                "action": action,
                "escalated": escalated,
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
                "to_reporter": to_reporter,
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
                    ReportItem,
                    parse_obj_as(
                        type_=ReportItem,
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

    async def pause_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MeasureResult]:
        """
        The platform's pause of an app, in one action, with or without a
        report: the site shows the paused page at once, its owner cannot
        resume it, and the owner gets the statement of reasons. A pause of
        an app the platform paused already changes nothing. It asks
        `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.
        - `app_deleting` (409): the app is being deleted.

        Parameters
        ----------
        id : str
            The app's id or slug.

        explanation : str

        ground : MeasureGround

        reason : str
            A reason of the decisions, or `removal_order`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasureResult]
            The app, and the owner's notice.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/pause",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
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
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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

    async def resume_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MeasureResult]:
        """
        Lifts the platform's pause: the site serves again, or stays
        unpublished when its owner had unpublished it before the pause. An
        app the platform has not paused is answered as it is. It asks
        `admin.access`.

        Refusals:

        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.

        Parameters
        ----------
        id : str
            The app's id or slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasureResult]
            The app.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/resume",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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

    async def takedown_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MeasureResult]:
        """
        Takes an app down: it stops serving at once, its slug is reserved
        for good, its listing goes, and its last version and repository are
        kept unserved for six months before they are deleted. The owner
        gets the statement of reasons. It asks `admin.access`.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it.
        - `forbidden` (403): the caller is not the platform admin.
        - `app_not_found` (404): no app has the id or slug.
        - `app_deleting` (409): the app is being deleted.

        Parameters
        ----------
        id : str
            The app's id or slug.

        explanation : str

        ground : MeasureGround

        reason : str
            A reason of the decisions, or `removal_order`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasureResult]
            The app, and the owner's notice.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/admin/{encode_path_param(id)}/takedown",
            method="POST",
            json={
                "explanation": explanation,
                "ground": ground,
                "reason": reason,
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
                    MeasureResult,
                    parse_obj_as(
                        type_=MeasureResult,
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
