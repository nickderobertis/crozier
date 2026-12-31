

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
from ..types.app import App
from ..types.app_deleting import AppDeleting
from ..types.app_list import AppList
from ..types.app_session_list import AppSessionList
from ..types.app_visits import AppVisits
from ..types.settings_update import SettingsUpdate
from ..types.visibility import Visibility
from .types.app_update_state import AppUpdateState
from .types.create_frame_pass_response import CreateFramePassResponse
from .types.get_app_response import GetAppResponse
from .types.list_apps_request_sort import ListAppsRequestSort
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        sort: typing.Optional[ListAppsRequestSort] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AppList]:
        """
        Lists the apps of the account or organization the token acts in, newest
        first, a page at a time. Each item carries everything a row of an apps
        list shows: the deploy its address serves and its newest preview, the
        session it was made in and the one that last published it, when it was
        last published, its picture, and the actions the caller may take on it
        now.

        An app that is being deleted is listed with the state `deleting` until its
        deletion finishes; a deleted app is not listed.

        When `has_more` is true, pass `next_cursor` back as `cursor` for the next
        page, with the same `sort`.

        With `id`, repeated up to 50 times, the answer is one page of the listed
        apps of this account or organization, in the order `sort` names, with
        `has_more` false and `next_cursor` null whatever `limit` is. An id of
        another account, of a deleted app, or of no app is left out, and the
        three read alike.

        Refusals:

        - `invalid_request` (400): `limit` is not an integer of at least 1, `sort` is neither `created` nor `published`, or `cursor` does not decode. `details.field` names the parameter.
        - `invalid_request` (400): `cursor` was made with another `sort`. `details.field` is `cursor` and `details.reason` is `sort_mismatch`.
        - `invalid_request` (400): `id` was given beside `cursor`. `details.field` is `cursor` and `details.reason` is `with_id`.
        - `invalid_request` (400): `id` was given more than 50 times. `details.field` is `id`, `details.reason` is `too_many` and `details.max` is 50.
        - `invalid_request` (400): an `id` is not a uuid. `details.field` is `id` and `details.reason` is `malformed`.
        - `forbidden` (403): the authorizer denied `app.list`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.

        Parameters
        ----------
        limit : typing.Optional[int]
            The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.

        cursor : typing.Optional[str]
            The `next_cursor` of the previous page; absent for the first.

        sort : typing.Optional[ListAppsRequestSort]
            The order: `created`, newest created first, or `published`, newest `published_at` first with the apps never published after them, newest created first.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            An app's id, repeated for each app to read, at most 50 times. The answer is the listed apps alone, in one page; absent, the list pages every app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AppList]
            One page of apps.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "sort": sort,
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppList,
                    parse_obj_as(
                        type_=AppList,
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

    def create_app(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        visibility: typing.Optional[Visibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[App]:
        """
        Creates an app and its git repository in the account or organization the
        token acts in, and answers 201 with the app.

        The body is optional and every field of it is optional. `visibility`
        defaults to `private`: the app opens for its owner, an organization's
        members and the people it is shared with, each after signing in, until
        a later change opens it to anyone with its address.

        `visibility` `public` is written as `unlisted`: the app opens for anyone
        who has its address and stays out of search engines. An app becomes
        `public` when its listing in the gallery is approved, and only then.

        With `slug`, the app takes that slug or the request is refused. Without it,
        the slug is derived from `name`, with a four-digit suffix when the derived
        slug is in use, or generated as `<adjective>-<noun>-<4 digits>` when there
        is no usable name.

        A slug this account deleted within the last seven days is held for it:
        creating an app on that slug restores the deleted app, with its id and its
        repository, and the answer carries `restored: true`. The delete removed the
        files of its deploys, so a restored app serves nothing until the next push
        builds one.

        Refusals:

        - `invalid_request` (400): `visibility` is outside the three. `details.field` is `visibility` and `details.reason` is `enum`.
        - `invalid_slug` (400): the slug breaks a rule. `details.reason` is one of `length`, `charset`, `boundary`, `double_hyphen`, `short` or `uuid`, the last for a slug in the form of an app's id.
        - `slug_reserved` (409): the slug is reserved. `details.slug` names it.
        - `slug_taken` (409): the slug is in use. `details.slug` names it.
        - `slug_held` (409): the slug is held for another account. `details.slug` names it, `details.released_at` when it was freed and `details.hold_ends_at` when the hold ends.
        - `slug_generation_failed` (503): five generated slugs were all in use. `details.attempts` is the count.
        - `repository_name_taken` (409): the account already has a repository named like the slug, under the handle or the organization's short name the app's repository would live under. No app is recorded. `details.stage` is `register` when the platform's registry holds the name and `create` when the git host does.
        - `repository_create_failed` (502): the repository could not be created, in which case no app is recorded. `details.stage` names the step that failed.
        - `repository_unavailable` (503): a restore could not bring the repository back.
        - `forbidden` (403): the authorizer denied `app.create`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - 400 as plain text, not the envelope: the body is not one JSON object, or carries a field outside the three.

        Parameters
        ----------
        name : typing.Optional[str]
            The display name. Without a `slug`, the slug is derived from it: lowercased, with every run of other characters than letters and digits turned into one hyphen. The app's name is the slug when this is absent or blank.

        slug : typing.Optional[str]
            The slug, which is the app's address: 1 to 40 lowercase letters, digits and single hyphens, not starting or ending with a hyphen. A slug shorter than 3 characters is refused unless the authorizer's answer admits short slugs.

        visibility : typing.Optional[Visibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[App]
            The app as created or restored.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps",
            method="POST",
            json={
                "name": name,
                "slug": slug,
                "visibility": visibility,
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
                    App,
                    parse_obj_as(
                        type_=App,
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

    def end_own_gate_sessions(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Ends every sign-in the caller has at private apps: the ones a frame
        pass made for a page that frames their apps, and the ones they made
        themselves at the gate's sign-in, on every browser. The back end of
        a page a person is signed in to calls it with the person's token
        when they sign out of that page, before it drops the token. Nothing
        else tells this API of that sign-out: a person who only ever saw
        their private apps in such a page never signed in at the gate, so
        the identity provider sends the gate no logout for them.

        Every app host's cookie bound to an ended session is refused at its
        next check, within 60 seconds by default and at most 600, the time
        the edge keeps an allow. A frame pass not yet used ends with its
        session. The cookie itself stays in the browser until it expires
        and admits nothing.

        The route names no app. The question is `gate.access` on the
        account the token acts in, asked of the installation's authorizer
        with the caller's token as it is: a person's token is allowed in
        their own account and an organization member's in the
        organization's. The sessions ended are those of the token's own
        subject, in every account, and nobody else's.

        The answer is 204 with no body whether or not a session existed.

        Refusals:

        - `forbidden` (403): the authorizer refuses the caller `gate.access` on the account. `details.reason` carries its reason: `session_read_only` for a hosted agent's session token, which ends none of the sessions of the person it acts for, and `grant` for a key whose grants do not name `gate.access` for every app.
        - `rate_limited` (429): the caller ended their sessions 30 times within a minute. `details.limit` and `details.window_seconds` name the limit. A call the authorizer refused is not counted, so a refused key of the same person does not use the limit up.
        - `authorizer_unavailable` (503): the authorizer gave no answer, and nothing was ended. Call again.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/gate/sessions",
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

    def get_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetAppResponse]:
        """
        Answers one app of the account or organization the token acts in.

        The path names the app by its slug or by its id. The id never changes,
        so a client that keeps an app's id finds the app after its owner
        renames it, here and on every route under this path, and reads its
        current slug from the answer. The answer is the same document either
        way.

        A value in the form of an id, a uuid such as
        `314317e6-8711-4520-9220-6c960ba5fa60`, names the app of this account
        with that id. No create or rename takes a slug of that form. An app
        that had one before keeps it and is found by it too, unless an app of
        this account has that value as its id, which is then the app found.

        Without a bearer it answers only an app anyone with its address may
        open, public or unlisted and published, among every account's apps,
        and only its id, slug, name and address (`OpenApp`). A copy that kept
        an app's id, such as a shared conversation's, reads the app's current
        address by it after a rename. Reads without a bearer are limited to
        120 a minute from one address, counted with those of an app's
        pictures, and no cache keeps the answer.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, a deleted app, or an app the caller may not read; without a bearer, also an app that is private or unpublished. Each answers the same, so neither a slug nor an id confirms that an app exists. `details.slug` names the slug or the id the path gave.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in; without a bearer, among every account's apps.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAppResponse]
            The app, and without a bearer the members of it anyone may read.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAppResponse,
                    parse_obj_as(
                        type_=GetAppResponse,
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

    def delete_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AppDeleting]:
        """
        Starts the deletion of an app and answers 202 at once. The app's state
        becomes `deleting` and its addresses stop serving it.

        The deletion then finishes on its own: the deploys still under way are
        canceled, the files of every deploy are removed, and the repository is
        deleted. Until then the app is still read and listed, as `deleting`, and
        still holds its slug.

        Once it has finished, the app answers `app_not_found` and its slug is held
        for this account for seven days, during which a create on that slug restores
        the app.

        Deleting an app that is already `deleting` answers the same 202.

        Refusals:

        - `forbidden` (403): the authorizer denied `app.delete`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `app_not_found` (404): the slug or id names no app of the account, or the authorizer denied and the caller may not read the app either. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AppDeleting]
            The deletion has started.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppDeleting,
                    parse_obj_as(
                        type_=AppDeleting,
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

    def update_app(
        self,
        slug_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        settings: typing.Optional[SettingsUpdate] = OMIT,
        slug: typing.Optional[str] = OMIT,
        state: typing.Optional[AppUpdateState] = OMIT,
        visibility: typing.Optional[Visibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[App]:
        """
        Changes any of the app's display name, slug, visibility, state and settings,
        and answers the app as changed.

        The body names at least one of them. The authorizer is asked once, with the
        keys the body changes.

        `slug` renames the app: every address of the app moves to the new slug, the
        repository's `push_url` changes with it while `clone_url` stays, and the old
        slug is held for this account for seven days. A new slug passes the same
        rules as a slug given to a create.

        `visibility` `public` is written as `unlisted` unless the app is public
        already: an app becomes `public` when its listing in the gallery is
        approved, and only then. `unlisted` opens the app to anyone who has its
        address, and `private` to its owner, an organization's members and the
        people it is shared with.

        `state` takes `paused` to unpublish an active app and `active` to publish
        it again. While it is unpublished, every address of the app answers 404
        `unpublished`, a push builds nothing, and nothing else is deleted:
        publishing again serves the same release at once. An app the platform
        paused stays paused.

        `settings` is merged into the stored settings key by key.

        The email address of the token's person becomes where the app's
        notices are sent: a gallery listing's decision, and a pause or a
        takedown. It is read from the token, never from the body, and is in
        no answer.

        Refusals:

        - `invalid_request` (400): the body is an empty object. `details.reason` is `empty`.
        - `invalid_request` (400): `name` is empty, `visibility` is outside the three, or `state` is outside the two. `details.field` names the field.
        - `setting_invalid` (400): a setting is refused. `details.key` names it, and `details.reason` is one of `type`, `range`, `unknown` or `platform_owned`.
        - `setting_unsupported` (400): the body names `allowed_emails`, which the platform no longer takes here. `details.key` names it, and `details.reason` is `access_list_at_platform`: the people who may open a private app are kept by the platform's sharing.
        - `invalid_slug` (400): the new slug breaks a rule. `details.reason` names the rule, `uuid` for a slug in the form of an app's id.
        - `slug_reserved` (409): the new slug is reserved. `details.slug` names it.
        - `slug_taken` (409): the new slug is in use or held for another account. `details.slug` names it.
        - `slug_held` (409): the repository's name is still held. `details.reason` is `repository_name_held`.
        - `repository_name_taken` (409): the account already has a repository named like the new slug, in which case nothing changes.
        - `app_deleting` (409): the app is being deleted.
        - `paused_by_platform` (403): `state` is `active` and the platform paused the app. `details.paused_by` names who paused it.
        - `repository_unavailable` (503): the repository could not be renamed, in which case nothing changes.
        - `forbidden` (403): the authorizer denied `app.settings`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `app_not_found` (404): the slug or id names no app of the account, or the authorizer denied and the caller may not read the app either. `details.slug` names the slug or the id the path gave.
        - 400 as plain text, not the envelope: the body is not one JSON object, or carries a field outside the five.

        Parameters
        ----------
        slug_path_param : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        name : typing.Optional[str]
            The display name, which may not be blank.

        settings : typing.Optional[SettingsUpdate]

        slug : typing.Optional[str]
            The new slug, under the rules of a create's slug. The app's own slug changes nothing.

        state : typing.Optional[AppUpdateState]
            `paused` pauses an active app and `active` resumes a paused one. The state the app already has changes nothing.

        visibility : typing.Optional[Visibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[App]
            The app as changed.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug_path_param)}",
            method="PATCH",
            json={
                "name": name,
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=SettingsUpdate, direction="write"
                ),
                "slug": slug,
                "state": state,
                "visibility": visibility,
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
                    App,
                    parse_obj_as(
                        type_=App,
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

    def create_frame_pass(
        self, slug: str, *, address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreateFramePassResponse]:
        """
        Hands the caller the address to point a frame at, so that a page on
        another site shows a private app to the person signed in to that page
        without a second sign-in. A private app's own sign-in is a page of
        the gate, which no frame of another site can show, so a frame of a
        private app's address shows a page that offers the app in a new tab.
        Call this route with the address of the app the frame is about to
        show, and use the `url` of the answer as the frame's address. The
        pass in it is redeemed only by a frame that a page of another site
        than the app's draws: opened in a tab, or drawn by a page under the
        apps domain, `url` answers 400 and the pass stays unused.

        `url` is on the same host as `address` and carries a pass good once,
        for that host, until `expires_at`, 60 seconds after the call. The
        app's host exchanges it for a cookie only a frame carries, good for
        one hour, and then shows the path, the query and the fragment of
        `address`. Ask again each time the frame is drawn, on every mount and
        reload: a pass is used by the first load, each pass is an hour of its
        own, and a second load of the same `url` shows the app only while the
        cookie of the first is still there.

        The pass is the caller's own: the question is `gate.access`, asked of
        the installation's authorizer with the caller's token as it is. A
        person's token is allowed for an app of their own account, and an
        organization member's for the organization's app. A hosted agent's
        session token is refused, and so is a key whose grants do not name
        `gate.access`.

        A frame that cannot show the app shows a page that offers it in a
        new tab, and that page posts one message to the page that frames it,
        `{"type": "latere:frame", "state": "expired"}` or
        `{"type": "latere:frame", "state": "refused"}`. Listen for it and act
        on the state.

        `expired` means no sign-in admits the frame: the hour ended, the
        person signed out or lost access, or the pass was used or older than
        60 seconds. Call this route again and point the frame at the new
        `url`, once; if that frame posts a message too, fall back.

        `refused` means the pass was redeemed and the browser sent no cookie
        back: it keeps none for a frame of another site, and a new pass ends
        the same way. Fall back to what the page shows without a frame.

        The installation names the origins whose pages may frame a private
        app. A page of any other origin is refused by the browser when it
        draws the frame, whatever pass it holds.

        When the person signs out of the page, end what the passes made
        with `DELETE /v1/apps/gate/sessions`.

        Refusals:

        - `frame_unavailable` (404): this installation names no origin that may frame a private app, so no frame pass is handed out.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `address` is not an `https` address on one of this app's hosts: `<slug>`, `next--<slug>`, or the host of one of its deploys that has a preview. `details.field` is `address`, and `details.reason` is `length`, `parse`, `scheme`, `host` or `path`. An address that is no `https` address at all is refused before the app is looked at, whatever the slug; one on a host that is not the app's is refused only to a caller the authorizer allowed, so a caller who may not read the app gets `app_not_found` for every address.
        - `forbidden` (403): the authorizer refuses the caller `gate.access` on an app the caller may read. `details.reason` carries its reason, such as `session_read_only` for a hosted agent's token and `grant` for a key.
        - `rate_limited` (429): the caller made 20 calls the authorizer allowed for this app within a minute. `details.limit` and `details.window_seconds` name the limit. A call the authorizer refused is not counted.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        address : str
            The address the frame is about to show: `https`, on one of this app's hosts, with the path, the query and the fragment the frame opens at.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateFramePassResponse]
            The address to point the frame at.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/frame",
            method="POST",
            json={
                "address": address,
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
                    CreateFramePassResponse,
                    parse_obj_as(
                        type_=CreateFramePassResponse,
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

    def list_app_sessions(
        self,
        slug: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AppSessionList]:
        """
        Lists the sessions that built the app, newest publish first, a page at a
        time: each session a deploy's commit names in its `Topos-Session`
        trailer, with when it first and last published a preview, how many
        previews it published, and whether its work reached the app's address.
        The session the app was created in comes last when no deploy names it.
        A deploy whose commit names no session is in no row.

        The list is an attribution, which grants nothing: a commit's trailer is
        written by whoever makes the commit. Open a session through the session
        service, which decides whether the caller may.

        When `has_more` is true, pass `next_cursor` back as `cursor` for the next
        page.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `limit` is not an integer of at least 1, or `cursor` does not decode. `details.field` names the parameter.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        limit : typing.Optional[int]
            The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.

        cursor : typing.Optional[str]
            The `next_cursor` of the previous page; absent for the first.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AppSessionList]
            One page of the app's sessions.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/sessions",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppSessionList,
                    parse_obj_as(
                        type_=AppSessionList,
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

    def read_app_visits(
        self, slug: str, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AppVisits]:
        """
        An app's page loads (`visits`) and the people who loaded a page
        (`visitors`) per UTC day, and their totals for today, the last 7
        days and the last 30 days, today included. A visit is a load of a
        page of the app's released site in a browser tab; a preview, a
        frame, a capture, a crawler and a request for a file that is no page
        are not counted. A visitor is counted once per day: a total of
        visitors over several days is the sum of each day's, so a person who
        came on three days is three. No cookie is set and no address is kept
        with the counts, which are kept 400 days.

        `days` lists one row per day, oldest first, from the later of the
        range's first day and the day the app was created, to today, with
        zeros for a day with nothing counted. `final` is false for a day
        whose count can still grow: today, and yesterday for 15 minutes
        after midnight UTC.

        It asks `app.read` about the app, so the owner of a personal app,
        every member of an organization that owns it, and a hosted agent's
        session acting for its person may read it.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `days` is not a whole number from 1 to 400. `details.field` is `days`.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        days : typing.Optional[int]
            How many days `days` lists, ending today, from 1 to 400; 30 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AppVisits]
            The app's visits.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/visits",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppVisits,
                    parse_obj_as(
                        type_=AppVisits,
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


class AsyncRawAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        sort: typing.Optional[ListAppsRequestSort] = None,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AppList]:
        """
        Lists the apps of the account or organization the token acts in, newest
        first, a page at a time. Each item carries everything a row of an apps
        list shows: the deploy its address serves and its newest preview, the
        session it was made in and the one that last published it, when it was
        last published, its picture, and the actions the caller may take on it
        now.

        An app that is being deleted is listed with the state `deleting` until its
        deletion finishes; a deleted app is not listed.

        When `has_more` is true, pass `next_cursor` back as `cursor` for the next
        page, with the same `sort`.

        With `id`, repeated up to 50 times, the answer is one page of the listed
        apps of this account or organization, in the order `sort` names, with
        `has_more` false and `next_cursor` null whatever `limit` is. An id of
        another account, of a deleted app, or of no app is left out, and the
        three read alike.

        Refusals:

        - `invalid_request` (400): `limit` is not an integer of at least 1, `sort` is neither `created` nor `published`, or `cursor` does not decode. `details.field` names the parameter.
        - `invalid_request` (400): `cursor` was made with another `sort`. `details.field` is `cursor` and `details.reason` is `sort_mismatch`.
        - `invalid_request` (400): `id` was given beside `cursor`. `details.field` is `cursor` and `details.reason` is `with_id`.
        - `invalid_request` (400): `id` was given more than 50 times. `details.field` is `id`, `details.reason` is `too_many` and `details.max` is 50.
        - `invalid_request` (400): an `id` is not a uuid. `details.field` is `id` and `details.reason` is `malformed`.
        - `forbidden` (403): the authorizer denied `app.list`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.

        Parameters
        ----------
        limit : typing.Optional[int]
            The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.

        cursor : typing.Optional[str]
            The `next_cursor` of the previous page; absent for the first.

        sort : typing.Optional[ListAppsRequestSort]
            The order: `created`, newest created first, or `published`, newest `published_at` first with the apps never published after them, newest created first.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            An app's id, repeated for each app to read, at most 50 times. The answer is the listed apps alone, in one page; absent, the list pages every app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AppList]
            One page of apps.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "sort": sort,
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppList,
                    parse_obj_as(
                        type_=AppList,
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

    async def create_app(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        visibility: typing.Optional[Visibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[App]:
        """
        Creates an app and its git repository in the account or organization the
        token acts in, and answers 201 with the app.

        The body is optional and every field of it is optional. `visibility`
        defaults to `private`: the app opens for its owner, an organization's
        members and the people it is shared with, each after signing in, until
        a later change opens it to anyone with its address.

        `visibility` `public` is written as `unlisted`: the app opens for anyone
        who has its address and stays out of search engines. An app becomes
        `public` when its listing in the gallery is approved, and only then.

        With `slug`, the app takes that slug or the request is refused. Without it,
        the slug is derived from `name`, with a four-digit suffix when the derived
        slug is in use, or generated as `<adjective>-<noun>-<4 digits>` when there
        is no usable name.

        A slug this account deleted within the last seven days is held for it:
        creating an app on that slug restores the deleted app, with its id and its
        repository, and the answer carries `restored: true`. The delete removed the
        files of its deploys, so a restored app serves nothing until the next push
        builds one.

        Refusals:

        - `invalid_request` (400): `visibility` is outside the three. `details.field` is `visibility` and `details.reason` is `enum`.
        - `invalid_slug` (400): the slug breaks a rule. `details.reason` is one of `length`, `charset`, `boundary`, `double_hyphen`, `short` or `uuid`, the last for a slug in the form of an app's id.
        - `slug_reserved` (409): the slug is reserved. `details.slug` names it.
        - `slug_taken` (409): the slug is in use. `details.slug` names it.
        - `slug_held` (409): the slug is held for another account. `details.slug` names it, `details.released_at` when it was freed and `details.hold_ends_at` when the hold ends.
        - `slug_generation_failed` (503): five generated slugs were all in use. `details.attempts` is the count.
        - `repository_name_taken` (409): the account already has a repository named like the slug, under the handle or the organization's short name the app's repository would live under. No app is recorded. `details.stage` is `register` when the platform's registry holds the name and `create` when the git host does.
        - `repository_create_failed` (502): the repository could not be created, in which case no app is recorded. `details.stage` names the step that failed.
        - `repository_unavailable` (503): a restore could not bring the repository back.
        - `forbidden` (403): the authorizer denied `app.create`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - 400 as plain text, not the envelope: the body is not one JSON object, or carries a field outside the three.

        Parameters
        ----------
        name : typing.Optional[str]
            The display name. Without a `slug`, the slug is derived from it: lowercased, with every run of other characters than letters and digits turned into one hyphen. The app's name is the slug when this is absent or blank.

        slug : typing.Optional[str]
            The slug, which is the app's address: 1 to 40 lowercase letters, digits and single hyphens, not starting or ending with a hyphen. A slug shorter than 3 characters is refused unless the authorizer's answer admits short slugs.

        visibility : typing.Optional[Visibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[App]
            The app as created or restored.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps",
            method="POST",
            json={
                "name": name,
                "slug": slug,
                "visibility": visibility,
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
                    App,
                    parse_obj_as(
                        type_=App,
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

    async def end_own_gate_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Ends every sign-in the caller has at private apps: the ones a frame
        pass made for a page that frames their apps, and the ones they made
        themselves at the gate's sign-in, on every browser. The back end of
        a page a person is signed in to calls it with the person's token
        when they sign out of that page, before it drops the token. Nothing
        else tells this API of that sign-out: a person who only ever saw
        their private apps in such a page never signed in at the gate, so
        the identity provider sends the gate no logout for them.

        Every app host's cookie bound to an ended session is refused at its
        next check, within 60 seconds by default and at most 600, the time
        the edge keeps an allow. A frame pass not yet used ends with its
        session. The cookie itself stays in the browser until it expires
        and admits nothing.

        The route names no app. The question is `gate.access` on the
        account the token acts in, asked of the installation's authorizer
        with the caller's token as it is: a person's token is allowed in
        their own account and an organization member's in the
        organization's. The sessions ended are those of the token's own
        subject, in every account, and nobody else's.

        The answer is 204 with no body whether or not a session existed.

        Refusals:

        - `forbidden` (403): the authorizer refuses the caller `gate.access` on the account. `details.reason` carries its reason: `session_read_only` for a hosted agent's session token, which ends none of the sessions of the person it acts for, and `grant` for a key whose grants do not name `gate.access` for every app.
        - `rate_limited` (429): the caller ended their sessions 30 times within a minute. `details.limit` and `details.window_seconds` name the limit. A call the authorizer refused is not counted, so a refused key of the same person does not use the limit up.
        - `authorizer_unavailable` (503): the authorizer gave no answer, and nothing was ended. Call again.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/gate/sessions",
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

    async def get_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetAppResponse]:
        """
        Answers one app of the account or organization the token acts in.

        The path names the app by its slug or by its id. The id never changes,
        so a client that keeps an app's id finds the app after its owner
        renames it, here and on every route under this path, and reads its
        current slug from the answer. The answer is the same document either
        way.

        A value in the form of an id, a uuid such as
        `314317e6-8711-4520-9220-6c960ba5fa60`, names the app of this account
        with that id. No create or rename takes a slug of that form. An app
        that had one before keeps it and is found by it too, unless an app of
        this account has that value as its id, which is then the app found.

        Without a bearer it answers only an app anyone with its address may
        open, public or unlisted and published, among every account's apps,
        and only its id, slug, name and address (`OpenApp`). A copy that kept
        an app's id, such as a shared conversation's, reads the app's current
        address by it after a rename. Reads without a bearer are limited to
        120 a minute from one address, counted with those of an app's
        pictures, and no cache keeps the answer.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, a deleted app, or an app the caller may not read; without a bearer, also an app that is private or unpublished. Each answers the same, so neither a slug nor an id confirms that an app exists. `details.slug` names the slug or the id the path gave.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in; without a bearer, among every account's apps.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAppResponse]
            The app, and without a bearer the members of it anyone may read.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAppResponse,
                    parse_obj_as(
                        type_=GetAppResponse,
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

    async def delete_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AppDeleting]:
        """
        Starts the deletion of an app and answers 202 at once. The app's state
        becomes `deleting` and its addresses stop serving it.

        The deletion then finishes on its own: the deploys still under way are
        canceled, the files of every deploy are removed, and the repository is
        deleted. Until then the app is still read and listed, as `deleting`, and
        still holds its slug.

        Once it has finished, the app answers `app_not_found` and its slug is held
        for this account for seven days, during which a create on that slug restores
        the app.

        Deleting an app that is already `deleting` answers the same 202.

        Refusals:

        - `forbidden` (403): the authorizer denied `app.delete`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `app_not_found` (404): the slug or id names no app of the account, or the authorizer denied and the caller may not read the app either. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AppDeleting]
            The deletion has started.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppDeleting,
                    parse_obj_as(
                        type_=AppDeleting,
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

    async def update_app(
        self,
        slug_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        settings: typing.Optional[SettingsUpdate] = OMIT,
        slug: typing.Optional[str] = OMIT,
        state: typing.Optional[AppUpdateState] = OMIT,
        visibility: typing.Optional[Visibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[App]:
        """
        Changes any of the app's display name, slug, visibility, state and settings,
        and answers the app as changed.

        The body names at least one of them. The authorizer is asked once, with the
        keys the body changes.

        `slug` renames the app: every address of the app moves to the new slug, the
        repository's `push_url` changes with it while `clone_url` stays, and the old
        slug is held for this account for seven days. A new slug passes the same
        rules as a slug given to a create.

        `visibility` `public` is written as `unlisted` unless the app is public
        already: an app becomes `public` when its listing in the gallery is
        approved, and only then. `unlisted` opens the app to anyone who has its
        address, and `private` to its owner, an organization's members and the
        people it is shared with.

        `state` takes `paused` to unpublish an active app and `active` to publish
        it again. While it is unpublished, every address of the app answers 404
        `unpublished`, a push builds nothing, and nothing else is deleted:
        publishing again serves the same release at once. An app the platform
        paused stays paused.

        `settings` is merged into the stored settings key by key.

        The email address of the token's person becomes where the app's
        notices are sent: a gallery listing's decision, and a pause or a
        takedown. It is read from the token, never from the body, and is in
        no answer.

        Refusals:

        - `invalid_request` (400): the body is an empty object. `details.reason` is `empty`.
        - `invalid_request` (400): `name` is empty, `visibility` is outside the three, or `state` is outside the two. `details.field` names the field.
        - `setting_invalid` (400): a setting is refused. `details.key` names it, and `details.reason` is one of `type`, `range`, `unknown` or `platform_owned`.
        - `setting_unsupported` (400): the body names `allowed_emails`, which the platform no longer takes here. `details.key` names it, and `details.reason` is `access_list_at_platform`: the people who may open a private app are kept by the platform's sharing.
        - `invalid_slug` (400): the new slug breaks a rule. `details.reason` names the rule, `uuid` for a slug in the form of an app's id.
        - `slug_reserved` (409): the new slug is reserved. `details.slug` names it.
        - `slug_taken` (409): the new slug is in use or held for another account. `details.slug` names it.
        - `slug_held` (409): the repository's name is still held. `details.reason` is `repository_name_held`.
        - `repository_name_taken` (409): the account already has a repository named like the new slug, in which case nothing changes.
        - `app_deleting` (409): the app is being deleted.
        - `paused_by_platform` (403): `state` is `active` and the platform paused the app. `details.paused_by` names who paused it.
        - `repository_unavailable` (503): the repository could not be renamed, in which case nothing changes.
        - `forbidden` (403): the authorizer denied `app.settings`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `app_not_found` (404): the slug or id names no app of the account, or the authorizer denied and the caller may not read the app either. `details.slug` names the slug or the id the path gave.
        - 400 as plain text, not the envelope: the body is not one JSON object, or carries a field outside the five.

        Parameters
        ----------
        slug_path_param : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        name : typing.Optional[str]
            The display name, which may not be blank.

        settings : typing.Optional[SettingsUpdate]

        slug : typing.Optional[str]
            The new slug, under the rules of a create's slug. The app's own slug changes nothing.

        state : typing.Optional[AppUpdateState]
            `paused` pauses an active app and `active` resumes a paused one. The state the app already has changes nothing.

        visibility : typing.Optional[Visibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[App]
            The app as changed.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug_path_param)}",
            method="PATCH",
            json={
                "name": name,
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=SettingsUpdate, direction="write"
                ),
                "slug": slug,
                "state": state,
                "visibility": visibility,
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
                    App,
                    parse_obj_as(
                        type_=App,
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

    async def create_frame_pass(
        self, slug: str, *, address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreateFramePassResponse]:
        """
        Hands the caller the address to point a frame at, so that a page on
        another site shows a private app to the person signed in to that page
        without a second sign-in. A private app's own sign-in is a page of
        the gate, which no frame of another site can show, so a frame of a
        private app's address shows a page that offers the app in a new tab.
        Call this route with the address of the app the frame is about to
        show, and use the `url` of the answer as the frame's address. The
        pass in it is redeemed only by a frame that a page of another site
        than the app's draws: opened in a tab, or drawn by a page under the
        apps domain, `url` answers 400 and the pass stays unused.

        `url` is on the same host as `address` and carries a pass good once,
        for that host, until `expires_at`, 60 seconds after the call. The
        app's host exchanges it for a cookie only a frame carries, good for
        one hour, and then shows the path, the query and the fragment of
        `address`. Ask again each time the frame is drawn, on every mount and
        reload: a pass is used by the first load, each pass is an hour of its
        own, and a second load of the same `url` shows the app only while the
        cookie of the first is still there.

        The pass is the caller's own: the question is `gate.access`, asked of
        the installation's authorizer with the caller's token as it is. A
        person's token is allowed for an app of their own account, and an
        organization member's for the organization's app. A hosted agent's
        session token is refused, and so is a key whose grants do not name
        `gate.access`.

        A frame that cannot show the app shows a page that offers it in a
        new tab, and that page posts one message to the page that frames it,
        `{"type": "latere:frame", "state": "expired"}` or
        `{"type": "latere:frame", "state": "refused"}`. Listen for it and act
        on the state.

        `expired` means no sign-in admits the frame: the hour ended, the
        person signed out or lost access, or the pass was used or older than
        60 seconds. Call this route again and point the frame at the new
        `url`, once; if that frame posts a message too, fall back.

        `refused` means the pass was redeemed and the browser sent no cookie
        back: it keeps none for a frame of another site, and a new pass ends
        the same way. Fall back to what the page shows without a frame.

        The installation names the origins whose pages may frame a private
        app. A page of any other origin is refused by the browser when it
        draws the frame, whatever pass it holds.

        When the person signs out of the page, end what the passes made
        with `DELETE /v1/apps/gate/sessions`.

        Refusals:

        - `frame_unavailable` (404): this installation names no origin that may frame a private app, so no frame pass is handed out.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `address` is not an `https` address on one of this app's hosts: `<slug>`, `next--<slug>`, or the host of one of its deploys that has a preview. `details.field` is `address`, and `details.reason` is `length`, `parse`, `scheme`, `host` or `path`. An address that is no `https` address at all is refused before the app is looked at, whatever the slug; one on a host that is not the app's is refused only to a caller the authorizer allowed, so a caller who may not read the app gets `app_not_found` for every address.
        - `forbidden` (403): the authorizer refuses the caller `gate.access` on an app the caller may read. `details.reason` carries its reason, such as `session_read_only` for a hosted agent's token and `grant` for a key.
        - `rate_limited` (429): the caller made 20 calls the authorizer allowed for this app within a minute. `details.limit` and `details.window_seconds` name the limit. A call the authorizer refused is not counted.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        address : str
            The address the frame is about to show: `https`, on one of this app's hosts, with the path, the query and the fragment the frame opens at.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateFramePassResponse]
            The address to point the frame at.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/frame",
            method="POST",
            json={
                "address": address,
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
                    CreateFramePassResponse,
                    parse_obj_as(
                        type_=CreateFramePassResponse,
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

    async def list_app_sessions(
        self,
        slug: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AppSessionList]:
        """
        Lists the sessions that built the app, newest publish first, a page at a
        time: each session a deploy's commit names in its `Topos-Session`
        trailer, with when it first and last published a preview, how many
        previews it published, and whether its work reached the app's address.
        The session the app was created in comes last when no deploy names it.
        A deploy whose commit names no session is in no row.

        The list is an attribution, which grants nothing: a commit's trailer is
        written by whoever makes the commit. Open a session through the session
        service, which decides whether the caller may.

        When `has_more` is true, pass `next_cursor` back as `cursor` for the next
        page.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `limit` is not an integer of at least 1, or `cursor` does not decode. `details.field` names the parameter.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        limit : typing.Optional[int]
            The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.

        cursor : typing.Optional[str]
            The `next_cursor` of the previous page; absent for the first.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AppSessionList]
            One page of the app's sessions.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/sessions",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppSessionList,
                    parse_obj_as(
                        type_=AppSessionList,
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

    async def read_app_visits(
        self, slug: str, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AppVisits]:
        """
        An app's page loads (`visits`) and the people who loaded a page
        (`visitors`) per UTC day, and their totals for today, the last 7
        days and the last 30 days, today included. A visit is a load of a
        page of the app's released site in a browser tab; a preview, a
        frame, a capture, a crawler and a request for a file that is no page
        are not counted. A visitor is counted once per day: a total of
        visitors over several days is the sum of each day's, so a person who
        came on three days is three. No cookie is set and no address is kept
        with the counts, which are kept 400 days.

        `days` lists one row per day, oldest first, from the later of the
        range's first day and the day the app was created, to today, with
        zeros for a day with nothing counted. `final` is false for a day
        whose count can still grow: today, and yesterday for 15 minutes
        after midnight UTC.

        It asks `app.read` about the app, so the owner of a personal app,
        every member of an organization that owns it, and a hosted agent's
        session acting for its person may read it.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
        - `invalid_request` (400): `days` is not a whole number from 1 to 400. `details.field` is `days`.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        days : typing.Optional[int]
            How many days `days` lists, ending today, from 1 to 400; 30 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AppVisits]
            The app's visits.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/visits",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppVisits,
                    parse_obj_as(
                        type_=AppVisits,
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
