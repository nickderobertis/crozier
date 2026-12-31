

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.gallery_card import GalleryCard
from ..types.gallery_page import GalleryPage
from ..types.listing import Listing
from .raw_client import AsyncRawGalleryClient, RawGalleryClient
from .types.ask_for_the_gallery_request_category import AskForTheGalleryRequestCategory
from .types.file_report_request_kind import FileReportRequestKind
from .types.file_report_request_reason import FileReportRequestReason
from .types.file_report_response import FileReportResponse
from .types.read_gallery_request_category import ReadGalleryRequestCategory


OMIT = typing.cast(typing.Any, ...)


class GalleryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGalleryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGalleryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGalleryClient
        """
        return self._raw_client

    def get_listing(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Listing:
        """
        The app's place in the gallery: the state of its listing, what its
        card says, a change waiting for review, the last decision's reasons
        in the reviewer's words with the rule they cite, and what the caller
        may do now. An app with no listing answers the state `none`.

        It asks `app.read`, then the question an ask for the gallery asks,
        without effect, so `actions` and `blocked` say what the caller may
        do: `blocked` names why they cannot ask now, the organization's
        gallery being off (`gallery_off_for_organization`), a role that may
        not change the app (`role_insufficient`), an app only invited people
        open (`listing_needs_public`), or an app with nothing published
        (`listing_app_unavailable`).

        Refusals:

        - `app_not_found` (404): no app of the caller's account has the slug or the id, or the caller may not read it.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The listing, or the state none.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.get_listing(
            slug="slug",
        )
        """
        _response = self._raw_client.get_listing(slug, request_options=request_options)
        return _response.data

    def ask_for_the_gallery(
        self,
        slug: str,
        *,
        category: AskForTheGalleryRequestCategory,
        summary: str,
        author: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Listing:
        """
        Asks to show the app in the gallery, changes what its card says, or
        asks again after a decline or a removal, with a category, one line
        and the name to show or null. A platform admin reviews every
        listing before it shows. A waiting listing takes the new card; a
        listed one keeps showing its approved card and holds the change
        beside it until it is decided, and a change back to the shown card
        withdraws the waiting change. The app keeps the visibility it has
        until an approval, which makes an app anyone with the link opens
        public, so search engines find it too.

        It asks `app.settings` with `listing` among the resource's keys,
        and `visibility` too while the app is unlisted.

        The email address of the token's person becomes where the app's
        notices are sent: the review's decision, and a pause or a takedown.
        It is read from the token, never from the body, and is in no answer.

        Refusals:

        - `listing_invalid` (400): `details.field` names the field and `details.reason` why.
        - `forbidden` (403): the authorizer refused; `details.reason` says why, such as `gallery_off_for_organization`.
        - `app_not_found` (404): no app of the caller's account has the slug.
        - `app_deleting` (409): the app is being deleted.
        - `listing_needs_public` (409): only invited people can open the app.
        - `listing_app_unavailable` (409): the app is unpublished, paused, or never released; `details.state` says which.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        category : AskForTheGalleryRequestCategory

        summary : str
            One line, no web address.

        author : typing.Optional[str]
            The name the card shows, or null for none.

        note : typing.Optional[str]
            A note to the reviewer, for another look after a removal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The listing as it stands after the ask.

        Examples
        --------
        from fern.gallery import AskForTheGalleryRequestCategory

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.ask_for_the_gallery(
            slug="slug",
            category=AskForTheGalleryRequestCategory.BUSINESS,
            summary="Bread, cakes and opening hours of a bakery in Ottensen.",
        )
        """
        _response = self._raw_client.ask_for_the_gallery(
            slug, category=category, summary=summary, author=author, note=note, request_options=request_options
        )
        return _response.data

    def withdraw_from_the_gallery(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Takes the app out of the gallery at once, whatever its listing's
        state; its history stays. An app the gallery had made public becomes
        unlisted with it: it keeps opening for anyone who has its address and
        leaves search engines. It answers 204 whether or not a listing
        existed. It asks `app.settings` with `listing` among the keys and
        `via` `withdraw`, which an organization's gallery setting never
        refuses.

        Refusals:

        - `forbidden` (403): the authorizer refused.
        - `app_not_found` (404): no app of the caller's account has the slug.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.withdraw_from_the_gallery(
            slug="slug",
        )
        """
        _response = self._raw_client.withdraw_from_the_gallery(slug, request_options=request_options)
        return _response.data

    def read_gallery(
        self,
        *,
        category: typing.Optional[ReadGalleryRequestCategory] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryPage:
        """
        The gallery's shown listings: the listed apps that are public and
        published. The first page carries the featured picks, at most six,
        newest pick first; then every page carries the rest, of one category
        or of all, in the order a platform admin chose, which `order` names:
        `newest`, newest listed first; `popular`, by the visitors of the days
        before today with a time decay; or `popular_random`, the same with a
        part left to a chance that stays fixed for a day. No answer carries a
        count. It reads no bearer and asks the authorizer nothing, so the
        answer is the same for everyone and a shared cache may hold it a
        minute; any origin may read it. While the gallery is not open, it
        answers an empty page.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `rate_limited` (429): more than 120 reads a minute came from one address.

        Parameters
        ----------
        category : typing.Optional[ReadGalleryRequestCategory]
            One category, or none for all.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Cards a page carries besides the picks, 24 by default and at most 48.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryPage
            One page of the gallery.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.read_gallery()
        """
        _response = self._raw_client.read_gallery(
            category=category, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def read_gallery_app(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> GalleryCard:
        """
        One shown listing's card, signed out, for its page. An app that is
        not shown answers one 404 whatever the reason, so the answer never
        says why.

        Refusals:

        - `listing_not_found` (404): the app is not in the gallery.
        - `rate_limited` (429): more than 120 reads a minute came from one address.

        Parameters
        ----------
        slug : str
            The app's slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryCard
            The card.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.read_gallery_app(
            slug="slug",
        )
        """
        _response = self._raw_client.read_gallery_app(slug, request_options=request_options)
        return _response.data

    def file_report(
        self,
        *,
        address: str,
        explanation: str,
        good_faith: bool,
        kind: FileReportRequestKind,
        reason: FileReportRequestReason,
        email: typing.Optional[str] = OMIT,
        law: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileReportResponse:
        """
        Reports an app on the apps domain that the reporter thinks is
        illegal or against the gallery's rules or the terms, listed in the
        gallery or not, signed out. A report changes nothing by itself: a
        person decides each one. A reporter who gives an email gets a
        receipt naming the reference and the address reported, and later
        the decision. The name and the email may be left out only for a
        report of harm to children. A browser may post it from the
        gallery's page alone. It asks the authorizer nothing.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it and `details.reason` why, `outside` for an address not on the apps domain.
        - `report_rate_exceeded` (429): five reports in an hour or twenty in a day came from one address; `details.retry_after` is in seconds.

        Parameters
        ----------
        address : str
            An https address on the apps domain.

        explanation : str

        good_faith : bool

        kind : FileReportRequestKind

        reason : FileReportRequestReason

        email : typing.Optional[str]

        law : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileReportResponse
            The report's reference.

        Examples
        --------
        from fern.gallery import FileReportRequestKind, FileReportRequestReason

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.gallery.file_report(
            address="https://paket-zustellung.latere.site/zahlung",
            email="ole@example.net",
            explanation="The page looks like a parcel service and asks for card details. It is not the real service.",
            good_faith=True,
            kind=FileReportRequestKind.ILLEGAL,
            law="Fraud",
            name="Ole Brandt",
            reason=FileReportRequestReason.SCAM,
        )
        """
        _response = self._raw_client.file_report(
            address=address,
            explanation=explanation,
            good_faith=good_faith,
            kind=kind,
            reason=reason,
            email=email,
            law=law,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncGalleryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGalleryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGalleryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGalleryClient
        """
        return self._raw_client

    async def get_listing(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Listing:
        """
        The app's place in the gallery: the state of its listing, what its
        card says, a change waiting for review, the last decision's reasons
        in the reviewer's words with the rule they cite, and what the caller
        may do now. An app with no listing answers the state `none`.

        It asks `app.read`, then the question an ask for the gallery asks,
        without effect, so `actions` and `blocked` say what the caller may
        do: `blocked` names why they cannot ask now, the organization's
        gallery being off (`gallery_off_for_organization`), a role that may
        not change the app (`role_insufficient`), an app only invited people
        open (`listing_needs_public`), or an app with nothing published
        (`listing_app_unavailable`).

        Refusals:

        - `app_not_found` (404): no app of the caller's account has the slug or the id, or the caller may not read it.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The listing, or the state none.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.get_listing(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_listing(slug, request_options=request_options)
        return _response.data

    async def ask_for_the_gallery(
        self,
        slug: str,
        *,
        category: AskForTheGalleryRequestCategory,
        summary: str,
        author: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Listing:
        """
        Asks to show the app in the gallery, changes what its card says, or
        asks again after a decline or a removal, with a category, one line
        and the name to show or null. A platform admin reviews every
        listing before it shows. A waiting listing takes the new card; a
        listed one keeps showing its approved card and holds the change
        beside it until it is decided, and a change back to the shown card
        withdraws the waiting change. The app keeps the visibility it has
        until an approval, which makes an app anyone with the link opens
        public, so search engines find it too.

        It asks `app.settings` with `listing` among the resource's keys,
        and `visibility` too while the app is unlisted.

        The email address of the token's person becomes where the app's
        notices are sent: the review's decision, and a pause or a takedown.
        It is read from the token, never from the body, and is in no answer.

        Refusals:

        - `listing_invalid` (400): `details.field` names the field and `details.reason` why.
        - `forbidden` (403): the authorizer refused; `details.reason` says why, such as `gallery_off_for_organization`.
        - `app_not_found` (404): no app of the caller's account has the slug.
        - `app_deleting` (409): the app is being deleted.
        - `listing_needs_public` (409): only invited people can open the app.
        - `listing_app_unavailable` (409): the app is unpublished, paused, or never released; `details.state` says which.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        category : AskForTheGalleryRequestCategory

        summary : str
            One line, no web address.

        author : typing.Optional[str]
            The name the card shows, or null for none.

        note : typing.Optional[str]
            A note to the reviewer, for another look after a removal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The listing as it stands after the ask.

        Examples
        --------
        import asyncio

        from fern.gallery import AskForTheGalleryRequestCategory

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.ask_for_the_gallery(
                slug="slug",
                category=AskForTheGalleryRequestCategory.BUSINESS,
                summary="Bread, cakes and opening hours of a bakery in Ottensen.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ask_for_the_gallery(
            slug, category=category, summary=summary, author=author, note=note, request_options=request_options
        )
        return _response.data

    async def withdraw_from_the_gallery(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Takes the app out of the gallery at once, whatever its listing's
        state; its history stays. An app the gallery had made public becomes
        unlisted with it: it keeps opening for anyone who has its address and
        leaves search engines. It answers 204 whether or not a listing
        existed. It asks `app.settings` with `listing` among the keys and
        `via` `withdraw`, which an organization's gallery setting never
        refuses.

        Refusals:

        - `forbidden` (403): the authorizer refused.
        - `app_not_found` (404): no app of the caller's account has the slug.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.withdraw_from_the_gallery(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.withdraw_from_the_gallery(slug, request_options=request_options)
        return _response.data

    async def read_gallery(
        self,
        *,
        category: typing.Optional[ReadGalleryRequestCategory] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryPage:
        """
        The gallery's shown listings: the listed apps that are public and
        published. The first page carries the featured picks, at most six,
        newest pick first; then every page carries the rest, of one category
        or of all, in the order a platform admin chose, which `order` names:
        `newest`, newest listed first; `popular`, by the visitors of the days
        before today with a time decay; or `popular_random`, the same with a
        part left to a chance that stays fixed for a day. No answer carries a
        count. It reads no bearer and asks the authorizer nothing, so the
        answer is the same for everyone and a shared cache may hold it a
        minute; any origin may read it. While the gallery is not open, it
        answers an empty page.

        Refusals:

        - `invalid_request` (400): a parameter is wrong; `details.field` names it.
        - `rate_limited` (429): more than 120 reads a minute came from one address.

        Parameters
        ----------
        category : typing.Optional[ReadGalleryRequestCategory]
            One category, or none for all.

        cursor : typing.Optional[str]
            The next page, from `next_cursor`.

        limit : typing.Optional[int]
            Cards a page carries besides the picks, 24 by default and at most 48.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryPage
            One page of the gallery.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.read_gallery()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_gallery(
            category=category, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def read_gallery_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GalleryCard:
        """
        One shown listing's card, signed out, for its page. An app that is
        not shown answers one 404 whatever the reason, so the answer never
        says why.

        Refusals:

        - `listing_not_found` (404): the app is not in the gallery.
        - `rate_limited` (429): more than 120 reads a minute came from one address.

        Parameters
        ----------
        slug : str
            The app's slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryCard
            The card.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.read_gallery_app(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_gallery_app(slug, request_options=request_options)
        return _response.data

    async def file_report(
        self,
        *,
        address: str,
        explanation: str,
        good_faith: bool,
        kind: FileReportRequestKind,
        reason: FileReportRequestReason,
        email: typing.Optional[str] = OMIT,
        law: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileReportResponse:
        """
        Reports an app on the apps domain that the reporter thinks is
        illegal or against the gallery's rules or the terms, listed in the
        gallery or not, signed out. A report changes nothing by itself: a
        person decides each one. A reporter who gives an email gets a
        receipt naming the reference and the address reported, and later
        the decision. The name and the email may be left out only for a
        report of harm to children. A browser may post it from the
        gallery's page alone. It asks the authorizer nothing.

        Refusals:

        - `invalid_request` (400): a field is wrong; `details.field` names it and `details.reason` why, `outside` for an address not on the apps domain.
        - `report_rate_exceeded` (429): five reports in an hour or twenty in a day came from one address; `details.retry_after` is in seconds.

        Parameters
        ----------
        address : str
            An https address on the apps domain.

        explanation : str

        good_faith : bool

        kind : FileReportRequestKind

        reason : FileReportRequestReason

        email : typing.Optional[str]

        law : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileReportResponse
            The report's reference.

        Examples
        --------
        import asyncio

        from fern.gallery import FileReportRequestKind, FileReportRequestReason

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gallery.file_report(
                address="https://paket-zustellung.latere.site/zahlung",
                email="ole@example.net",
                explanation="The page looks like a parcel service and asks for card details. It is not the real service.",
                good_faith=True,
                kind=FileReportRequestKind.ILLEGAL,
                law="Fraud",
                name="Ole Brandt",
                reason=FileReportRequestReason.SCAM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.file_report(
            address=address,
            explanation=explanation,
            good_faith=good_faith,
            kind=kind,
            reason=reason,
            email=email,
            law=law,
            name=name,
            request_options=request_options,
        )
        return _response.data
