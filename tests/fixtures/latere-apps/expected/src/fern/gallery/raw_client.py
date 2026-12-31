

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.gallery_card import GalleryCard
from ..types.gallery_page import GalleryPage
from ..types.listing import Listing
from .types.ask_for_the_gallery_request_category import AskForTheGalleryRequestCategory
from .types.file_report_request_kind import FileReportRequestKind
from .types.file_report_request_reason import FileReportRequestReason
from .types.file_report_response import FileReportResponse
from .types.read_gallery_request_category import ReadGalleryRequestCategory
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGalleryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_listing(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Listing]:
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
        HttpResponse[Listing]
            The listing, or the state none.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Listing,
                    parse_obj_as(
                        type_=Listing,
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

    def ask_for_the_gallery(
        self,
        slug: str,
        *,
        category: AskForTheGalleryRequestCategory,
        summary: str,
        author: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Listing]:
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
        HttpResponse[Listing]
            The listing as it stands after the ask.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="PUT",
            json={
                "author": author,
                "category": category,
                "note": note,
                "summary": summary,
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
                    Listing,
                    parse_obj_as(
                        type_=Listing,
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

    def withdraw_from_the_gallery(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_gallery(
        self,
        *,
        category: typing.Optional[ReadGalleryRequestCategory] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GalleryPage]:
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
        HttpResponse[GalleryPage]
            One page of the gallery.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/gallery",
            method="GET",
            params={
                "category": category,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryPage,
                    parse_obj_as(
                        type_=GalleryPage,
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

    def read_gallery_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GalleryCard]:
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
        HttpResponse[GalleryCard]
            The card.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/gallery/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryCard,
                    parse_obj_as(
                        type_=GalleryCard,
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
    ) -> HttpResponse[FileReportResponse]:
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
        HttpResponse[FileReportResponse]
            The report's reference.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/reports",
            method="POST",
            json={
                "address": address,
                "email": email,
                "explanation": explanation,
                "good_faith": good_faith,
                "kind": kind,
                "law": law,
                "name": name,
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
                    FileReportResponse,
                    parse_obj_as(
                        type_=FileReportResponse,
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


class AsyncRawGalleryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_listing(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Listing]:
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
        AsyncHttpResponse[Listing]
            The listing, or the state none.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Listing,
                    parse_obj_as(
                        type_=Listing,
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

    async def ask_for_the_gallery(
        self,
        slug: str,
        *,
        category: AskForTheGalleryRequestCategory,
        summary: str,
        author: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Listing]:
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
        AsyncHttpResponse[Listing]
            The listing as it stands after the ask.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="PUT",
            json={
                "author": author,
                "category": category,
                "note": note,
                "summary": summary,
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
                    Listing,
                    parse_obj_as(
                        type_=Listing,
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

    async def withdraw_from_the_gallery(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/listing",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_gallery(
        self,
        *,
        category: typing.Optional[ReadGalleryRequestCategory] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GalleryPage]:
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
        AsyncHttpResponse[GalleryPage]
            One page of the gallery.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/gallery",
            method="GET",
            params={
                "category": category,
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryPage,
                    parse_obj_as(
                        type_=GalleryPage,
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

    async def read_gallery_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GalleryCard]:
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
        AsyncHttpResponse[GalleryCard]
            The card.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/gallery/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GalleryCard,
                    parse_obj_as(
                        type_=GalleryCard,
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
    ) -> AsyncHttpResponse[FileReportResponse]:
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
        AsyncHttpResponse[FileReportResponse]
            The report's reference.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/reports",
            method="POST",
            json={
                "address": address,
                "email": email,
                "explanation": explanation,
                "good_faith": good_faith,
                "kind": kind,
                "law": law,
                "name": name,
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
                    FileReportResponse,
                    parse_obj_as(
                        type_=FileReportResponse,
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
