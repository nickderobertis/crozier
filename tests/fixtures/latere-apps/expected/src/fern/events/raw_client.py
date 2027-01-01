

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
from ..types.delivery_result import DeliveryResult
from ..types.gate_session import GateSession
from .types.check_access_response import CheckAccessResponse
from .types.end_gate_sessions_response import EndGateSessionsResponse
from .types.mint_access_pass_response import MintAccessPassResponse
from .types.open_by_password_response import OpenByPasswordResponse
from .types.redeem_access_pass_request_kind import RedeemAccessPassRequestKind
from .types.redeem_access_pass_response import RedeemAccessPassResponse
from .types.repository_event_pusher import RepositoryEventPusher
from .types.repository_event_updates_item import RepositoryEventUpdatesItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def check_access(
        self,
        *,
        project: str,
        host: str,
        session: typing.Optional[str] = None,
        insula_capture_pass: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CheckAccessResponse]:
        """
        The edge's check of a request on a private address: whether it may
        pass the gate, and for how many seconds the edge may keep that answer.
        The caller is the edge, with the bearer of the installation's internal
        routes. It is not under the API root: under a base path it stays at
        `/internal`.

        With `session`, the request carried the address's access cookie: the
        gate session it names is loaded, and the authorizer is asked
        `gate.access` of the app as the person signed in, with their subject,
        their organizations and the email address the identity provider
        verified at sign-in. A session that is gone answers the reason
        `session`; a deny answers the authorizer's reason.

        A session a password opened names no person. It admits on the one app
        it was opened for and answers the reason `password_session` on any
        other, without a question. On its own app the authorizer is asked
        `gate.access` as the installation's own client, with `via`
        `password_session` and the `password_version` the visitor was let in
        with; a password replaced or removed since answers `password_changed`.

        Without it, the request carried `X-Insula-Capture-Pass`: the pass is
        verified for `host`; then the authorizer is asked `gate.access` of the
        app as the installation's own client, with `via` `capture` in the
        resource. A pass that does not verify, an app or host that does not
        match, and a deny are each answered `admit` false with a reason, which
        the edge treats as a request without a pass.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        project : str
            The app's id, from the edge's route of the host.

        host : str
            The host the request was addressed to.

        session : typing.Optional[str]
            The gate session the access cookie names, 32 bytes in hex.

        insula_capture_pass : typing.Optional[str]
            The capture pass the request carried, when it carried no access cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CheckAccessResponse]
            Whether the request may pass, and for how long the answer holds.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/access",
            method="GET",
            params={
                "project": project,
                "host": host,
                "session": session,
            },
            headers={
                "X-Insula-Capture-Pass": str(insula_capture_pass) if insula_capture_pass is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CheckAccessResponse,
                    parse_obj_as(
                        type_=CheckAccessResponse,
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

    def mint_access_pass(
        self, *, host: str, project: str, session: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MintAccessPassResponse]:
        """
        The gate's request for a one-time pass to a private app's host, made
        once the visitor is signed in at the gate. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        The gate session is loaded and the authorizer is asked `gate.access`
        of the app as the access check asks it. On an allow, a pass is written
        for `host` and answered: good once, for that host, for 60 seconds. On
        a deny no pass is written, and the answer carries the reason and the
        address the visitor is signed in with, which the gate's page shows. A
        session that is gone answers the reason `session`, and the gate signs
        the visitor in again.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        host : str
            The host the visitor asked for.

        project : str
            The app's id, from the edge's route of the host.

        session : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MintAccessPassResponse]
            A pass, or why not.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/access/passes",
            method="POST",
            json={
                "host": host,
                "project": project,
                "session": session,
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
                    MintAccessPassResponse,
                    parse_obj_as(
                        type_=MintAccessPassResponse,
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

    def redeem_access_pass(
        self,
        *,
        host: str,
        pass_: str,
        kind: typing.Optional[RedeemAccessPassRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RedeemAccessPassResponse]:
        """
        The edge's redemption of a pass on the host it arrived at, before the
        edge sets the host's access cookie. The caller is the edge, with the
        bearer of the installation's internal routes. It is not under the API
        root: under a base path it stays at `/internal`.

        The pass's MAC is verified for `host` as the `kind` the edge names
        and its expiry read; then its row is deleted, which is its one use.
        The answer names the gate session and when it ends, which the cookie
        lives no longer than. `kind` is the path the pass arrived on: `access`
        for `/.latere/access`, and `frame` for `/.latere/frame`, where the
        edge sets the cookie a frame of another site carries. A pass of one
        kind is refused as the other with the reason `mac`, and keeps its one
        use.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `access_pass_invalid` (400): the pass is not good for this host now. `details.reason` is `malformed`, `mac`, `host`, `expired` or `used`, and `details.host` names the host.
        - `invalid_request` (400): `kind` is neither `access` nor `frame`. `details.field` is `kind`.

        Parameters
        ----------
        host : str

        pass_ : str

        kind : typing.Optional[RedeemAccessPassRequestKind]
            What the pass is redeemed as, the kind of the path it arrived on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RedeemAccessPassResponse]
            The session the pass names.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/access/passes/redeem",
            method="POST",
            json={
                "host": host,
                "kind": kind,
                "pass": pass_,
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
                    RedeemAccessPassResponse,
                    parse_obj_as(
                        type_=RedeemAccessPassResponse,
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

    def open_by_password(
        self,
        *,
        host: str,
        project: str,
        proof: str,
        session: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OpenByPasswordResponse]:
        """
        The gate's question whether a password opens a private app, asked
        when a visitor types one on the gate's page. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        The edge sends a proof of what the visitor typed and never the
        password. The authorizer, which keeps the password, is asked
        `gate.access` of the app as the installation's own client, with `via`
        `password` and the proof. On an allow a session is written for the
        visit, bound to this app and to the version of the password it was let
        in with, naming no person, for 24 hours, and a pass is written for
        `host` and answered: good once, for that host, for 60 seconds, and
        redeemed as any access pass. A browser that names the visit it
        already holds as `session` is answered with a pass for that visit and
        no new one. An app holds at most 5,000 live visits, and the one that
        opens past that ends the oldest. On a deny nothing is written and the
        answer carries the reason: `no_password`, `password_required` or
        `password_wrong`, or another reason of the authorizer's.

        An empty `proof` opens nothing. It asks only whether the app has a
        password, which the deny `password_required` says, and is how the gate
        learns to show its password page. The app's name is answered with
        `password_required` and `password_wrong` alone, since that page shows
        it.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `proof` is neither empty nor 43 characters of base64url. `details.field` is `proof`, and the value is in no answer.
        - `authorizer_unavailable` (503): the authorizer gave no answer, or allowed a question that carried no proof, or allowed without naming the password's version.

        Parameters
        ----------
        host : str
            The host the visitor asked for.

        project : str
            The app's id, from the edge's route of the host.

        proof : str
            SHA-256 over `latere-app-password/v1`, a zero byte, the app's id in lower case, a zero byte and the password, in base64url with no padding; or empty, to ask whether the app has a password.

        session : typing.Optional[str]
            The visit the visitor's browser already holds for this app, 32 bytes in hex, when the gate's cookie names one. A right password is answered with a pass for that visit while it is live, this app's and of the password's current version, and no second one is opened.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OpenByPasswordResponse]
            A pass and the visit's session, or why not.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/access/password",
            method="POST",
            json={
                "host": host,
                "project": project,
                "proof": proof,
                "session": session,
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
                    OpenByPasswordResponse,
                    parse_obj_as(
                        type_=OpenByPasswordResponse,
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

    def internal_gallery(
        self, *, category: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        The edge's read of the gallery for the page at the apps domain's
        apex: whether the gallery is open, and the first page of one
        category or of all. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): a parameter is wrong.

        Parameters
        ----------
        category : typing.Optional[str]
            One category, or none for all.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Whether the gallery is open, and the page.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/gallery",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def internal_gallery_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        The edge's read of one app's card for its page: whether the gallery
        is open, and the card, null when the app is not shown. The caller
        is the edge, with the internal bearer.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        slug : str
            The app's slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Whether the gallery is open, and the card.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/gallery/apps/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def internal_gallery_sitemap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        The edge's read of every shown app's slug for the gallery's sitemap,
        newest listed first. The caller is the edge, with the internal
        bearer.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Whether the gallery is open, and the slugs.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/gallery/sitemap",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def create_gate_session(
        self,
        *,
        sub: str,
        email: typing.Optional[str] = OMIT,
        org_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GateSession]:
        """
        The session one sign-in at the gate creates, for 24 hours. The caller
        is the edge, after it verified the identity provider's ID token and
        listed the visitor's organizations once. `email` is the address the
        ID token verified, empty when it verified none. No token is stored.
        The caller is the edge, with the bearer of the installation's
        internal routes. It is not under the API root: under a base path it
        stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `sub` is missing, a field is too long, or an organization id is not a uuid. `details.reason` names the field.

        Parameters
        ----------
        sub : str

        email : typing.Optional[str]

        org_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GateSession]
            The session.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/gate/sessions",
            method="POST",
            json={
                "email": email,
                "org_ids": org_ids,
                "sub": sub,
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
                    GateSession,
                    parse_obj_as(
                        type_=GateSession,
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

    def end_gate_sessions(
        self, *, sub: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EndGateSessionsResponse]:
        """
        The identity provider's back-channel logout of a person: every gate
        session of `sub` is deleted with its passes, and every host's access
        cookie bound to them is refused at its next uncached check. The edge
        receives the logout token on the gate's host and verifies it against
        the issuer's keys before it calls this route. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `sub` is missing. `details.reason` is `sub`.

        Parameters
        ----------
        sub : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EndGateSessionsResponse]
            How many sessions ended.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/gate/sessions/end",
            method="POST",
            json={
                "sub": sub,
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
                    EndGateSessionsResponse,
                    parse_obj_as(
                        type_=EndGateSessionsResponse,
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

    def get_gate_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GateSession]:
        """
        Who a live gate session is, for the gate's own page. A session a
        password opened answers `password` true and no subject and no address:
        it is a visit to one app and nobody's sign-in. The caller is the
        edge, with the bearer of the installation's internal routes. It is not
        under the API root: under a base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `not_found` (404): no live session has this id. `details.reason` is `session`.

        Parameters
        ----------
        id : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GateSession]
            The session.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/gate/sessions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GateSession,
                    parse_obj_as(
                        type_=GateSession,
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

    def delete_gate_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Signing out at the gate. Every gate session of the person the
        session is goes with it, as on the issuer's back-channel logout: the
        gate's own on each browser, and the ones a frame pass made for the
        person's pages on another site. Their passes go with them, and every
        host's access cookie and frame cookie bound to one is refused at its
        next uncached check. A session that is already gone answers the same
        204. A session a password opened is no person's: it alone is deleted,
        with its passes. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root: under a
        base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        id : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"internal/gate/sessions/{encode_path_param(id)}",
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

    def deliver_repository_event(
        self,
        *,
        origo_delivery: typing.Optional[str] = None,
        origo_event: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        kind_detail: typing.Optional[str] = OMIT,
        pusher: typing.Optional[RepositoryEventPusher] = OMIT,
        repo: typing.Optional[str] = OMIT,
        updates: typing.Optional[typing.Sequence[RepositoryEventUpdatesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeliveryResult]:
        """
        The sink the platform delivers the events of the app repositories to. It
        answers 200 with what the delivery did: `processed`, `duplicate` or
        `ignored`.

        The caller is the platform's service account, and the route is served only
        by an installation that reads the app repositories. It is not under the API
        root: under a base path it stays at `/internal`.

        The delivery's id is `Origo-Delivery`, or the body's `id` without the
        header, and its kind is `Origo-Event`, or the body's `kind`. The id of a
        push is recorded with what the delivery creates, so a second delivery of
        one push creates nothing and is answered `duplicate`.

        A `renamed` or `transferred` delivery moves the app's push and SSH
        addresses to the owner name its repository has now, read from the
        repository rather than from the event, and is answered `processed`. Its id
        is not recorded, so a second delivery reads the name again. One whose
        repository was deleted is answered `ignored`.

        A delivery of any other kind, whose `repo` names no app, or a push whose
        app is deleted is answered `ignored`.

        For a push, every update of a branch becomes a preview deploy, after
        `deploy.create` is asked for the pusher, and every update of a tag that
        starts with `v` becomes a release, after `app.release` is asked for the
        pusher. A denied preview creates nothing, and a denied release is recorded
        as `refused`. An update that deletes its reference is skipped.

        Refusals:

        - `invalid_request` (400): the body is not JSON or is larger than 1 MiB. `details.reason` is `body`.
        - `invalid_request` (400): the delivery id is missing or longer than 128 characters. `details.reason` is `delivery`.
        - `forbidden` (403): the authorizer denied `event.deliver`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `authorizer_unavailable` (503): the authorizer gave no answer. The delivery was not processed and is to be delivered again.
        - `repository_unavailable` (503): the repository did not answer. The delivery was not processed and is to be delivered again.

        Parameters
        ----------
        origo_delivery : typing.Optional[str]
            The delivery's id, at most 128 characters. The body's `id` is used without it.

        origo_event : typing.Optional[str]
            The event's kind. The body's `kind` is used without it.

        id : typing.Optional[str]
            The delivery's id, used when `Origo-Delivery` is absent.

        kind : typing.Optional[str]
            The event's kind, used when `Origo-Event` is absent. Only `push` is acted on.

        kind_detail : typing.Optional[str]

        pusher : typing.Optional[RepositoryEventPusher]

        repo : typing.Optional[str]
            The repository's id, which is the id of its app.

        updates : typing.Optional[typing.Sequence[RepositoryEventUpdatesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeliveryResult]
            What the delivery did.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/git/events",
            method="POST",
            json={
                "id": id,
                "kind": kind,
                "kind_detail": kind_detail,
                "pusher": convert_and_respect_annotation_metadata(
                    object_=pusher, annotation=RepositoryEventPusher, direction="write"
                ),
                "repo": repo,
                "updates": convert_and_respect_annotation_metadata(
                    object_=updates, annotation=typing.Sequence[RepositoryEventUpdatesItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "Origo-Delivery": str(origo_delivery) if origo_delivery is not None else None,
                "Origo-Event": str(origo_event) if origo_event is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeliveryResult,
                    parse_obj_as(
                        type_=DeliveryResult,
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

    def internal_record_visits(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        An edge replica's batch of counted visits: per UTC day and app, the
        page loads and the hashes of the visitors seen since its last batch,
        at most 2,000 pairs of an app and a day and 10,000 hashes. The api
        writes it in one statement: a hash already in the app's set of the
        day, from any replica, adds no visitor. The days it takes run from
        the first whose count is not final to tomorrow, by its clock; the
        visits of any other day are answered as `late` and dropped. An app
        that no longer exists is dropped. The caller is the edge, with the
        bearer of the installation's internal routes. It is not under the
        API root.

        A body that is not one JSON object of this shape is 400.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): a day, an app id, a count or a hash is malformed, an app has more visitors than visits, or the batch is over its bounds. `details.field` names it.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            The visits recorded and the visits dropped as late.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/visits",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def internal_visit_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        The edge's read of the keys it hashes visitors with: the key of the
        api's UTC today and of its tomorrow, each 32 random bytes as hex,
        made the first time its day is asked for and the same on every read
        after. A day's key is deleted with its visitor set 15 minutes after
        the day ends. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            The keys of today and tomorrow.
        """
        _response = self._client_wrapper.httpx_client.request(
            "internal/visits/keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def check_access(
        self,
        *,
        project: str,
        host: str,
        session: typing.Optional[str] = None,
        insula_capture_pass: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CheckAccessResponse]:
        """
        The edge's check of a request on a private address: whether it may
        pass the gate, and for how many seconds the edge may keep that answer.
        The caller is the edge, with the bearer of the installation's internal
        routes. It is not under the API root: under a base path it stays at
        `/internal`.

        With `session`, the request carried the address's access cookie: the
        gate session it names is loaded, and the authorizer is asked
        `gate.access` of the app as the person signed in, with their subject,
        their organizations and the email address the identity provider
        verified at sign-in. A session that is gone answers the reason
        `session`; a deny answers the authorizer's reason.

        A session a password opened names no person. It admits on the one app
        it was opened for and answers the reason `password_session` on any
        other, without a question. On its own app the authorizer is asked
        `gate.access` as the installation's own client, with `via`
        `password_session` and the `password_version` the visitor was let in
        with; a password replaced or removed since answers `password_changed`.

        Without it, the request carried `X-Insula-Capture-Pass`: the pass is
        verified for `host`; then the authorizer is asked `gate.access` of the
        app as the installation's own client, with `via` `capture` in the
        resource. A pass that does not verify, an app or host that does not
        match, and a deny are each answered `admit` false with a reason, which
        the edge treats as a request without a pass.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        project : str
            The app's id, from the edge's route of the host.

        host : str
            The host the request was addressed to.

        session : typing.Optional[str]
            The gate session the access cookie names, 32 bytes in hex.

        insula_capture_pass : typing.Optional[str]
            The capture pass the request carried, when it carried no access cookie.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CheckAccessResponse]
            Whether the request may pass, and for how long the answer holds.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/access",
            method="GET",
            params={
                "project": project,
                "host": host,
                "session": session,
            },
            headers={
                "X-Insula-Capture-Pass": str(insula_capture_pass) if insula_capture_pass is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CheckAccessResponse,
                    parse_obj_as(
                        type_=CheckAccessResponse,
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

    async def mint_access_pass(
        self, *, host: str, project: str, session: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MintAccessPassResponse]:
        """
        The gate's request for a one-time pass to a private app's host, made
        once the visitor is signed in at the gate. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        The gate session is loaded and the authorizer is asked `gate.access`
        of the app as the access check asks it. On an allow, a pass is written
        for `host` and answered: good once, for that host, for 60 seconds. On
        a deny no pass is written, and the answer carries the reason and the
        address the visitor is signed in with, which the gate's page shows. A
        session that is gone answers the reason `session`, and the gate signs
        the visitor in again.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `authorizer_unavailable` (503): the authorizer gave no answer.

        Parameters
        ----------
        host : str
            The host the visitor asked for.

        project : str
            The app's id, from the edge's route of the host.

        session : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MintAccessPassResponse]
            A pass, or why not.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/access/passes",
            method="POST",
            json={
                "host": host,
                "project": project,
                "session": session,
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
                    MintAccessPassResponse,
                    parse_obj_as(
                        type_=MintAccessPassResponse,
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

    async def redeem_access_pass(
        self,
        *,
        host: str,
        pass_: str,
        kind: typing.Optional[RedeemAccessPassRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RedeemAccessPassResponse]:
        """
        The edge's redemption of a pass on the host it arrived at, before the
        edge sets the host's access cookie. The caller is the edge, with the
        bearer of the installation's internal routes. It is not under the API
        root: under a base path it stays at `/internal`.

        The pass's MAC is verified for `host` as the `kind` the edge names
        and its expiry read; then its row is deleted, which is its one use.
        The answer names the gate session and when it ends, which the cookie
        lives no longer than. `kind` is the path the pass arrived on: `access`
        for `/.latere/access`, and `frame` for `/.latere/frame`, where the
        edge sets the cookie a frame of another site carries. A pass of one
        kind is refused as the other with the reason `mac`, and keeps its one
        use.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `access_pass_invalid` (400): the pass is not good for this host now. `details.reason` is `malformed`, `mac`, `host`, `expired` or `used`, and `details.host` names the host.
        - `invalid_request` (400): `kind` is neither `access` nor `frame`. `details.field` is `kind`.

        Parameters
        ----------
        host : str

        pass_ : str

        kind : typing.Optional[RedeemAccessPassRequestKind]
            What the pass is redeemed as, the kind of the path it arrived on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RedeemAccessPassResponse]
            The session the pass names.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/access/passes/redeem",
            method="POST",
            json={
                "host": host,
                "kind": kind,
                "pass": pass_,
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
                    RedeemAccessPassResponse,
                    parse_obj_as(
                        type_=RedeemAccessPassResponse,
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

    async def open_by_password(
        self,
        *,
        host: str,
        project: str,
        proof: str,
        session: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OpenByPasswordResponse]:
        """
        The gate's question whether a password opens a private app, asked
        when a visitor types one on the gate's page. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        The edge sends a proof of what the visitor typed and never the
        password. The authorizer, which keeps the password, is asked
        `gate.access` of the app as the installation's own client, with `via`
        `password` and the proof. On an allow a session is written for the
        visit, bound to this app and to the version of the password it was let
        in with, naming no person, for 24 hours, and a pass is written for
        `host` and answered: good once, for that host, for 60 seconds, and
        redeemed as any access pass. A browser that names the visit it
        already holds as `session` is answered with a pass for that visit and
        no new one. An app holds at most 5,000 live visits, and the one that
        opens past that ends the oldest. On a deny nothing is written and the
        answer carries the reason: `no_password`, `password_required` or
        `password_wrong`, or another reason of the authorizer's.

        An empty `proof` opens nothing. It asks only whether the app has a
        password, which the deny `password_required` says, and is how the gate
        learns to show its password page. The app's name is answered with
        `password_required` and `password_wrong` alone, since that page shows
        it.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `proof` is neither empty nor 43 characters of base64url. `details.field` is `proof`, and the value is in no answer.
        - `authorizer_unavailable` (503): the authorizer gave no answer, or allowed a question that carried no proof, or allowed without naming the password's version.

        Parameters
        ----------
        host : str
            The host the visitor asked for.

        project : str
            The app's id, from the edge's route of the host.

        proof : str
            SHA-256 over `latere-app-password/v1`, a zero byte, the app's id in lower case, a zero byte and the password, in base64url with no padding; or empty, to ask whether the app has a password.

        session : typing.Optional[str]
            The visit the visitor's browser already holds for this app, 32 bytes in hex, when the gate's cookie names one. A right password is answered with a pass for that visit while it is live, this app's and of the password's current version, and no second one is opened.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OpenByPasswordResponse]
            A pass and the visit's session, or why not.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/access/password",
            method="POST",
            json={
                "host": host,
                "project": project,
                "proof": proof,
                "session": session,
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
                    OpenByPasswordResponse,
                    parse_obj_as(
                        type_=OpenByPasswordResponse,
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

    async def internal_gallery(
        self, *, category: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        The edge's read of the gallery for the page at the apps domain's
        apex: whether the gallery is open, and the first page of one
        category or of all. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): a parameter is wrong.

        Parameters
        ----------
        category : typing.Optional[str]
            One category, or none for all.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Whether the gallery is open, and the page.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/gallery",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def internal_gallery_app(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        The edge's read of one app's card for its page: whether the gallery
        is open, and the card, null when the app is not shown. The caller
        is the edge, with the internal bearer.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        slug : str
            The app's slug.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Whether the gallery is open, and the card.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/gallery/apps/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def internal_gallery_sitemap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        The edge's read of every shown app's slug for the gallery's sitemap,
        newest listed first. The caller is the edge, with the internal
        bearer.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Whether the gallery is open, and the slugs.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/gallery/sitemap",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def create_gate_session(
        self,
        *,
        sub: str,
        email: typing.Optional[str] = OMIT,
        org_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GateSession]:
        """
        The session one sign-in at the gate creates, for 24 hours. The caller
        is the edge, after it verified the identity provider's ID token and
        listed the visitor's organizations once. `email` is the address the
        ID token verified, empty when it verified none. No token is stored.
        The caller is the edge, with the bearer of the installation's
        internal routes. It is not under the API root: under a base path it
        stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `sub` is missing, a field is too long, or an organization id is not a uuid. `details.reason` names the field.

        Parameters
        ----------
        sub : str

        email : typing.Optional[str]

        org_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GateSession]
            The session.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/gate/sessions",
            method="POST",
            json={
                "email": email,
                "org_ids": org_ids,
                "sub": sub,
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
                    GateSession,
                    parse_obj_as(
                        type_=GateSession,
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

    async def end_gate_sessions(
        self, *, sub: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EndGateSessionsResponse]:
        """
        The identity provider's back-channel logout of a person: every gate
        session of `sub` is deleted with its passes, and every host's access
        cookie bound to them is refused at its next uncached check. The edge
        receives the logout token on the gate's host and verifies it against
        the issuer's keys before it calls this route. The caller is the edge,
        with the bearer of the installation's internal routes. It is not under
        the API root: under a base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): `sub` is missing. `details.reason` is `sub`.

        Parameters
        ----------
        sub : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EndGateSessionsResponse]
            How many sessions ended.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/gate/sessions/end",
            method="POST",
            json={
                "sub": sub,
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
                    EndGateSessionsResponse,
                    parse_obj_as(
                        type_=EndGateSessionsResponse,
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

    async def get_gate_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GateSession]:
        """
        Who a live gate session is, for the gate's own page. A session a
        password opened answers `password` true and no subject and no address:
        it is a visit to one app and nobody's sign-in. The caller is the
        edge, with the bearer of the installation's internal routes. It is not
        under the API root: under a base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `not_found` (404): no live session has this id. `details.reason` is `session`.

        Parameters
        ----------
        id : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GateSession]
            The session.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/gate/sessions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GateSession,
                    parse_obj_as(
                        type_=GateSession,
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

    async def delete_gate_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Signing out at the gate. Every gate session of the person the
        session is goes with it, as on the issuer's back-channel logout: the
        gate's own on each browser, and the ones a frame pass made for the
        person's pages on another site. Their passes go with them, and every
        host's access cookie and frame cookie bound to one is refused at its
        next uncached check. A session that is already gone answers the same
        204. A session a password opened is no person's: it alone is deleted,
        with its passes. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root: under a
        base path it stays at `/internal`.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        id : str
            The gate session, 32 bytes in hex.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"internal/gate/sessions/{encode_path_param(id)}",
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

    async def deliver_repository_event(
        self,
        *,
        origo_delivery: typing.Optional[str] = None,
        origo_event: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        kind_detail: typing.Optional[str] = OMIT,
        pusher: typing.Optional[RepositoryEventPusher] = OMIT,
        repo: typing.Optional[str] = OMIT,
        updates: typing.Optional[typing.Sequence[RepositoryEventUpdatesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeliveryResult]:
        """
        The sink the platform delivers the events of the app repositories to. It
        answers 200 with what the delivery did: `processed`, `duplicate` or
        `ignored`.

        The caller is the platform's service account, and the route is served only
        by an installation that reads the app repositories. It is not under the API
        root: under a base path it stays at `/internal`.

        The delivery's id is `Origo-Delivery`, or the body's `id` without the
        header, and its kind is `Origo-Event`, or the body's `kind`. The id of a
        push is recorded with what the delivery creates, so a second delivery of
        one push creates nothing and is answered `duplicate`.

        A `renamed` or `transferred` delivery moves the app's push and SSH
        addresses to the owner name its repository has now, read from the
        repository rather than from the event, and is answered `processed`. Its id
        is not recorded, so a second delivery reads the name again. One whose
        repository was deleted is answered `ignored`.

        A delivery of any other kind, whose `repo` names no app, or a push whose
        app is deleted is answered `ignored`.

        For a push, every update of a branch becomes a preview deploy, after
        `deploy.create` is asked for the pusher, and every update of a tag that
        starts with `v` becomes a release, after `app.release` is asked for the
        pusher. A denied preview creates nothing, and a denied release is recorded
        as `refused`. An update that deletes its reference is skipped.

        Refusals:

        - `invalid_request` (400): the body is not JSON or is larger than 1 MiB. `details.reason` is `body`.
        - `invalid_request` (400): the delivery id is missing or longer than 128 characters. `details.reason` is `delivery`.
        - `forbidden` (403): the authorizer denied `event.deliver`. `details.action` names the action, and `details.reason` the authorizer's reason when it gave one.
        - `authorizer_unavailable` (503): the authorizer gave no answer. The delivery was not processed and is to be delivered again.
        - `repository_unavailable` (503): the repository did not answer. The delivery was not processed and is to be delivered again.

        Parameters
        ----------
        origo_delivery : typing.Optional[str]
            The delivery's id, at most 128 characters. The body's `id` is used without it.

        origo_event : typing.Optional[str]
            The event's kind. The body's `kind` is used without it.

        id : typing.Optional[str]
            The delivery's id, used when `Origo-Delivery` is absent.

        kind : typing.Optional[str]
            The event's kind, used when `Origo-Event` is absent. Only `push` is acted on.

        kind_detail : typing.Optional[str]

        pusher : typing.Optional[RepositoryEventPusher]

        repo : typing.Optional[str]
            The repository's id, which is the id of its app.

        updates : typing.Optional[typing.Sequence[RepositoryEventUpdatesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeliveryResult]
            What the delivery did.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/git/events",
            method="POST",
            json={
                "id": id,
                "kind": kind,
                "kind_detail": kind_detail,
                "pusher": convert_and_respect_annotation_metadata(
                    object_=pusher, annotation=RepositoryEventPusher, direction="write"
                ),
                "repo": repo,
                "updates": convert_and_respect_annotation_metadata(
                    object_=updates, annotation=typing.Sequence[RepositoryEventUpdatesItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "Origo-Delivery": str(origo_delivery) if origo_delivery is not None else None,
                "Origo-Event": str(origo_event) if origo_event is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeliveryResult,
                    parse_obj_as(
                        type_=DeliveryResult,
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

    async def internal_record_visits(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        An edge replica's batch of counted visits: per UTC day and app, the
        page loads and the hashes of the visitors seen since its last batch,
        at most 2,000 pairs of an app and a day and 10,000 hashes. The api
        writes it in one statement: a hash already in the app's set of the
        day, from any replica, adds no visitor. The days it takes run from
        the first whose count is not final to tomorrow, by its clock; the
        visits of any other day are answered as `late` and dropped. An app
        that no longer exists is dropped. The caller is the edge, with the
        bearer of the installation's internal routes. It is not under the
        API root.

        A body that is not one JSON object of this shape is 400.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.
        - `invalid_request` (400): a day, an app id, a count or a hash is malformed, an app has more visitors than visits, or the batch is over its bounds. `details.field` names it.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            The visits recorded and the visits dropped as late.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/visits",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def internal_visit_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        The edge's read of the keys it hashes visitors with: the key of the
        api's UTC today and of its tomorrow, each 32 random bytes as hex,
        made the first time its day is asked for and the same on every read
        after. A day's key is deleted with its visitor set 15 minutes after
        the day ends. The caller is the edge, with the bearer of the
        installation's internal routes. It is not under the API root.

        Refusals:

        - `unauthenticated` (401): the bearer is not the internal one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            The keys of today and tomorrow.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "internal/visits/keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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
