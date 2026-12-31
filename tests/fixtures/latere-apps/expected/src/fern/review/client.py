

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.gallery_ranking import GalleryRanking
from ..types.listing_item import ListingItem
from ..types.measure_ground import MeasureGround
from ..types.measure_result import MeasureResult
from ..types.report_item import ReportItem
from .raw_client import AsyncRawReviewClient, RawReviewClient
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


OMIT = typing.cast(typing.Any, ...)


class ReviewClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReviewClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReviewClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReviewClient
        """
        return self._raw_client

    def get_gallery_ranking(self, *, request_options: typing.Optional[RequestOptions] = None) -> GalleryRanking:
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
        GalleryRanking
            The gallery's ranking setting.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.get_gallery_ranking()
        """
        _response = self._raw_client.get_gallery_ranking(request_options=request_options)
        return _response.data

    def put_gallery_ranking(
        self,
        *,
        algorithm: PutGalleryRankingRequestAlgorithm,
        half_life_days: int,
        random_share: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryRanking:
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
        GalleryRanking
            The setting as stored.

        Examples
        --------
        from fern.review import PutGalleryRankingRequestAlgorithm

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.put_gallery_ranking(
            algorithm=PutGalleryRankingRequestAlgorithm.POPULAR_RANDOM,
            half_life_days=7,
            random_share=0.2,
        )
        """
        _response = self._raw_client.put_gallery_ranking(
            algorithm=algorithm,
            half_life_days=half_life_days,
            random_share=random_share,
            request_options=request_options,
        )
        return _response.data

    def list_listings(
        self,
        *,
        state: typing.Optional[ListListingsRequestState] = None,
        changed: typing.Optional[bool] = None,
        reported: typing.Optional[bool] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListListingsResponse:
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
        ListListingsResponse
            One page of listings.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.list_listings()
        """
        _response = self._raw_client.list_listings(
            state=state, changed=changed, reported=reported, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def decide_listing(
        self,
        app_id: str,
        *,
        outcome: DecisionOutcome,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecisionGround] = OMIT,
        reason: typing.Optional[DecisionReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingItem:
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
        ListingItem
            The listing after the decision.

        Examples
        --------
        from fern.review import DecisionGround, DecisionOutcome, DecisionReason

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.decide_listing(
            app_id="app_id",
            explanation="The line names the street but not what the site is for. Say what a visitor can do there.",
            ground=DecisionGround.GALLERY_RULES,
            outcome=DecisionOutcome.DECLINE,
            reason=DecisionReason.SUMMARY_UNCLEAR,
        )
        """
        _response = self._raw_client.decide_listing(
            app_id,
            outcome=outcome,
            explanation=explanation,
            ground=ground,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def feature_listing(
        self, app_id: str, *, featured: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ListingItem:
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
        ListingItem
            The listing after the change.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.feature_listing(
            app_id="app_id",
            featured=True,
        )
        """
        _response = self._raw_client.feature_listing(app_id, featured=featured, request_options=request_options)
        return _response.data

    def lookup_app(self, *, address: str, request_options: typing.Optional[RequestOptions] = None) -> LookupAppResponse:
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
        LookupAppResponse
            The app.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.lookup_app(
            address="address",
        )
        """
        _response = self._raw_client.lookup_app(address=address, request_options=request_options)
        return _response.data

    def list_reports(
        self,
        *,
        state: typing.Optional[ListReportsRequestState] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListReportsResponse:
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
        ListReportsResponse
            One page of reports.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.list_reports()
        """
        _response = self._raw_client.list_reports(
            state=state, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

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
    ) -> ReportItem:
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
        ReportItem
            The report after the decision.

        Examples
        --------
        from fern.review import DecideReportRequestAction, DecideReportRequestGround

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.decide_report(
            id="id",
            action=DecideReportRequestAction.PAUSE,
            escalated=False,
            explanation="The page imitates a parcel service to collect card details.",
            ground=DecideReportRequestGround.LAW,
            reason="illegal",
            to_reporter="We paused the site. Thank you for telling us.",
        )
        """
        _response = self._raw_client.decide_report(
            id,
            action=action,
            escalated=escalated,
            explanation=explanation,
            ground=ground,
            reason=reason,
            to_reporter=to_reporter,
            request_options=request_options,
        )
        return _response.data

    def pause_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasureResult:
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
        MeasureResult
            The app, and the owner's notice.

        Examples
        --------
        from fern import FernApi, MeasureGround

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.pause_app(
            id="id",
            explanation="A removal order of the Bundeskriminalamt names this site.",
            ground=MeasureGround.LAW,
            reason="removal_order",
        )
        """
        _response = self._raw_client.pause_app(
            id, explanation=explanation, ground=ground, reason=reason, request_options=request_options
        )
        return _response.data

    def resume_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> MeasureResult:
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
        MeasureResult
            The app.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.resume_app(
            id="id",
        )
        """
        _response = self._raw_client.resume_app(id, request_options=request_options)
        return _response.data

    def takedown_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasureResult:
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
        MeasureResult
            The app, and the owner's notice.

        Examples
        --------
        from fern import FernApi, MeasureGround

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.review.takedown_app(
            id="id",
            explanation="explanation",
            ground=MeasureGround.GALLERY_RULES,
            reason="reason",
        )
        """
        _response = self._raw_client.takedown_app(
            id, explanation=explanation, ground=ground, reason=reason, request_options=request_options
        )
        return _response.data


class AsyncReviewClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReviewClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReviewClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReviewClient
        """
        return self._raw_client

    async def get_gallery_ranking(self, *, request_options: typing.Optional[RequestOptions] = None) -> GalleryRanking:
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
        GalleryRanking
            The gallery's ranking setting.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.get_gallery_ranking()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_gallery_ranking(request_options=request_options)
        return _response.data

    async def put_gallery_ranking(
        self,
        *,
        algorithm: PutGalleryRankingRequestAlgorithm,
        half_life_days: int,
        random_share: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryRanking:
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
        GalleryRanking
            The setting as stored.

        Examples
        --------
        import asyncio

        from fern.review import PutGalleryRankingRequestAlgorithm

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.put_gallery_ranking(
                algorithm=PutGalleryRankingRequestAlgorithm.POPULAR_RANDOM,
                half_life_days=7,
                random_share=0.2,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_gallery_ranking(
            algorithm=algorithm,
            half_life_days=half_life_days,
            random_share=random_share,
            request_options=request_options,
        )
        return _response.data

    async def list_listings(
        self,
        *,
        state: typing.Optional[ListListingsRequestState] = None,
        changed: typing.Optional[bool] = None,
        reported: typing.Optional[bool] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListListingsResponse:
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
        ListListingsResponse
            One page of listings.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.list_listings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_listings(
            state=state, changed=changed, reported=reported, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def decide_listing(
        self,
        app_id: str,
        *,
        outcome: DecisionOutcome,
        explanation: typing.Optional[str] = OMIT,
        ground: typing.Optional[DecisionGround] = OMIT,
        reason: typing.Optional[DecisionReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingItem:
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
        ListingItem
            The listing after the decision.

        Examples
        --------
        import asyncio

        from fern.review import DecisionGround, DecisionOutcome, DecisionReason

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.decide_listing(
                app_id="app_id",
                explanation="The line names the street but not what the site is for. Say what a visitor can do there.",
                ground=DecisionGround.GALLERY_RULES,
                outcome=DecisionOutcome.DECLINE,
                reason=DecisionReason.SUMMARY_UNCLEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decide_listing(
            app_id,
            outcome=outcome,
            explanation=explanation,
            ground=ground,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def feature_listing(
        self, app_id: str, *, featured: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ListingItem:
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
        ListingItem
            The listing after the change.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.feature_listing(
                app_id="app_id",
                featured=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.feature_listing(app_id, featured=featured, request_options=request_options)
        return _response.data

    async def lookup_app(
        self, *, address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LookupAppResponse:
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
        LookupAppResponse
            The app.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.lookup_app(
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lookup_app(address=address, request_options=request_options)
        return _response.data

    async def list_reports(
        self,
        *,
        state: typing.Optional[ListReportsRequestState] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListReportsResponse:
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
        ListReportsResponse
            One page of reports.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.list_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_reports(
            state=state, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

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
    ) -> ReportItem:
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
        ReportItem
            The report after the decision.

        Examples
        --------
        import asyncio

        from fern.review import DecideReportRequestAction, DecideReportRequestGround

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.decide_report(
                id="id",
                action=DecideReportRequestAction.PAUSE,
                escalated=False,
                explanation="The page imitates a parcel service to collect card details.",
                ground=DecideReportRequestGround.LAW,
                reason="illegal",
                to_reporter="We paused the site. Thank you for telling us.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decide_report(
            id,
            action=action,
            escalated=escalated,
            explanation=explanation,
            ground=ground,
            reason=reason,
            to_reporter=to_reporter,
            request_options=request_options,
        )
        return _response.data

    async def pause_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasureResult:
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
        MeasureResult
            The app, and the owner's notice.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MeasureGround

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.pause_app(
                id="id",
                explanation="A removal order of the Bundeskriminalamt names this site.",
                ground=MeasureGround.LAW,
                reason="removal_order",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_app(
            id, explanation=explanation, ground=ground, reason=reason, request_options=request_options
        )
        return _response.data

    async def resume_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> MeasureResult:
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
        MeasureResult
            The app.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.resume_app(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_app(id, request_options=request_options)
        return _response.data

    async def takedown_app(
        self,
        id: str,
        *,
        explanation: str,
        ground: MeasureGround,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasureResult:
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
        MeasureResult
            The app, and the owner's notice.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MeasureGround

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.review.takedown_app(
                id="id",
                explanation="explanation",
                ground=MeasureGround.GALLERY_RULES,
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.takedown_app(
            id, explanation=explanation, ground=ground, reason=reason, request_options=request_options
        )
        return _response.data
