# Reference
## events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L38-L121">check_access</a>(...) -> CheckAccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.check_access(
    project="project",
    host="host",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `str` — The app's id, from the edge's route of the host.
    
</dd>
</dl>

<dl>
<dd>

**host:** `str` — The host the request was addressed to.
    
</dd>
</dl>

<dl>
<dd>

**session:** `typing.Optional[str]` — The gate session the access cookie names, 32 bytes in hex.
    
</dd>
</dl>

<dl>
<dd>

**insula_capture_pass:** `typing.Optional[str]` — The capture pass the request carried, when it carried no access cookie.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L123-L180">mint_access_pass</a>(...) -> MintAccessPassResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.mint_access_pass(
    host="tide-tables.latere.site",
    project="5c1e2f4a-7b8c-4d9e-8f0a-1b2c3d4e5f6a",
    session="6f0c0a4bd2d3e5f8a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**host:** `str` — The host the visitor asked for.
    
</dd>
</dl>

<dl>
<dd>

**project:** `str` — The app's id, from the edge's route of the host.
    
</dd>
</dl>

<dl>
<dd>

**session:** `str` — The gate session, 32 bytes in hex.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L182-L246">redeem_access_pass</a>(...) -> RedeemAccessPassResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.events import RedeemAccessPassRequestKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.redeem_access_pass(
    host="tide-tables.latere.site",
    kind=RedeemAccessPassRequestKind.ACCESS,
    pass_="3q2-7wAAAAAAAAAAAAAAAGb9e1AAAAAAp5Yx8m1kQ2Vr",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**host:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pass:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[RedeemAccessPassRequestKind]` — What the pass is redeemed as, the kind of the path it arrived on.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L248-L327">open_by_password</a>(...) -> OpenByPasswordResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.open_by_password(
    host="tide-tables.latere.site",
    project="7d1f0a52-3c4b-4e6f-8a9b-0c1d2e3f4a5b",
    proof="CuqMtp3FL4uprQsDM1bVr4NGjtKIdAbA_qxHHaFupT4",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**host:** `str` — The host the visitor asked for.
    
</dd>
</dl>

<dl>
<dd>

**project:** `str` — The app's id, from the edge's route of the host.
    
</dd>
</dl>

<dl>
<dd>

**proof:** `str` — SHA-256 over `latere-app-password/v1`, a zero byte, the app's id in lower case, a zero byte and the password, in base64url with no padding; or empty, to ask whether the app has a password.
    
</dd>
</dl>

<dl>
<dd>

**session:** `typing.Optional[str]` — The visit the visitor's browser already holds for this app, 32 bytes in hex, when the gate's cookie names one. A right password is answered with a pass for that visit while it is live, this app's and of the password's current version, and no second one is opened.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L329-L366">internal_gallery</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The edge's read of the gallery for the page at the apps domain's
apex: whether the gallery is open, and the first page of one
category or of all. The caller is the edge, with the bearer of the
installation's internal routes. It is not under the API root.

Refusals:

- `unauthenticated` (401): the bearer is not the internal one.
- `invalid_request` (400): a parameter is wrong.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.internal_gallery()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `typing.Optional[str]` — One category, or none for all.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L368-L403">internal_gallery_app</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The edge's read of one app's card for its page: whether the gallery
is open, and the card, null when the app is not shown. The caller
is the edge, with the internal bearer.

Refusals:

- `unauthenticated` (401): the bearer is not the internal one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.internal_gallery_app(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L405-L435">internal_gallery_sitemap</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The edge's read of every shown app's slug for the gallery's sitemap,
newest listed first. The caller is the edge, with the internal
bearer.

Refusals:

- `unauthenticated` (401): the bearer is not the internal one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.internal_gallery_sitemap()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L437-L491">create_gate_session</a>(...) -> GateSession</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.create_gate_session(
    email="ines@example.com",
    org_ids=[
        "org_ids"
    ],
    sub="0b6f0e4e-6a5d-4c1e-9d2f-3a4b5c6d7e8f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sub:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**org_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L493-L534">end_gate_sessions</a>(...) -> EndGateSessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.end_gate_sessions(
    sub="0b6f0e4e-6a5d-4c1e-9d2f-3a4b5c6d7e8f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sub:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L536-L574">get_gate_session</a>(...) -> GateSession</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Who a live gate session is, for the gate's own page. A session a
password opened answers `password` true and no subject and no address:
it is a visit to one app and nobody's sign-in. The caller is the
edge, with the bearer of the installation's internal routes. It is not
under the API root: under a base path it stays at `/internal`.

Refusals:

- `unauthenticated` (401): the bearer is not the internal one.
- `not_found` (404): no live session has this id. `details.reason` is `session`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.get_gate_session(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The gate session, 32 bytes in hex.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L576-L617">delete_gate_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.delete_gate_session(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The gate session, 32 bytes in hex.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L619-L720">deliver_repository_event</a>(...) -> DeliveryResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.deliver_repository_event()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**origo_delivery:** `typing.Optional[str]` — The delivery's id, at most 128 characters. The body's `id` is used without it.
    
</dd>
</dl>

<dl>
<dd>

**origo_event:** `typing.Optional[str]` — The event's kind. The body's `kind` is used without it.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — The delivery's id, used when `Origo-Delivery` is absent.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[str]` — The event's kind, used when `Origo-Event` is absent. Only `push` is acted on.
    
</dd>
</dl>

<dl>
<dd>

**kind_detail:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**pusher:** `typing.Optional[RepositoryEventPusher]` 
    
</dd>
</dl>

<dl>
<dd>

**repo:** `typing.Optional[str]` — The repository's id, which is the id of its app.
    
</dd>
</dl>

<dl>
<dd>

**updates:** `typing.Optional[typing.List[RepositoryEventUpdatesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L722-L784">internal_record_visits</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.internal_record_visits(
    request={"days": [{"apps": [{"app": "314317e6-8711-4520-9220-6c960ba5fa60", "visitors": ["5f2b7c0e9a1d4c3b8e6f0a2d4c6b8e1f", "0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f"], "visits": 3}], "day": "2026-10-12"}]},
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Any` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L786-L819">internal_visit_keys</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The edge's read of the keys it hashes visitors with: the key of the
api's UTC today and of its tomorrow, each 32 random bytes as hex,
made the first time its day is asked for and the same on every read
after. A day's key is deleted with its visitor set 15 minutes after
the day ends. The caller is the edge, with the bearer of the
installation's internal routes. It is not under the API root.

Refusals:

- `unauthenticated` (401): the bearer is not the internal one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.internal_visit_keys()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## apps
<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L39-L111">list_apps</a>(...) -> AppList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.list_apps()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The `next_cursor` of the previous page; absent for the first.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[ListAppsRequestSort]` — The order: `created`, newest created first, or `published`, newest `published_at` first with the apps never published after them, newest created first.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — An app's id, repeated for each app to read, at most 50 times. The answer is the listed apps alone, in one page; absent, the list pages every app.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L113-L192">create_app</a>(...) -> App</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Visibility
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.create_app(
    name="Hello",
    visibility=Visibility.PUBLIC,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — The display name. Without a `slug`, the slug is derived from it: lowercased, with every run of other characters than letters and digits turned into one hyphen. The app's name is the slug when this is absent or blank.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — The slug, which is the app's address: 1 to 40 lowercase letters, digits and single hyphens, not starting or ending with a hyphen. A slug shorter than 3 characters is refused unless the authorizer's answer admits short slugs.
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[Visibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L194-L245">end_own_gate_sessions</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.end_own_gate_sessions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L247-L302">get_app</a>(...) -> GetAppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.get_app(
    slug="hello-20417",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in; without a bearer, among every account's apps.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L304-L350">delete_app</a>(...) -> AppDeleting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.delete_app(
    slug="hello-20417",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L352-L459">update_app</a>(...) -> App</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.update_app(
    slug_path_param="hello-20417",
    name="Hello",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug_path_param:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The display name, which may not be blank.
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[SettingsUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — The new slug, under the rules of a create's slug. The app's own slug changes nothing.
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[AppUpdateState]` — `paused` pauses an active app and `active` resumes a paused one. The state the app already has changes nothing.
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[Visibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L461-L551">create_frame_pass</a>(...) -> CreateFramePassResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.create_frame_pass(
    slug="tide-tables",
    address="https://tide-tables.latere.site/harbors/?day=today",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` — The address the frame is about to show: `https`, on one of this app's hosts, with the path, the query and the fragment the frame opens at.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L553-L614">list_app_sessions</a>(...) -> AppSessionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.list_app_sessions(
    slug="hello-20417",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The page size, an integer of at least 1, 50 when absent. A value above 200 is served as 200.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The `next_cursor` of the previous page; absent for the first.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L616-L674">read_app_visits</a>(...) -> AppVisits</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.read_app_visits(
    slug="kornhaus",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**days:** `typing.Optional[int]` — How many days `days` lists, ending today, from 1 to 400; 30 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## review
<details><summary><code>client.review.<a href="src/fern/review/client.py#L44-L77">get_gallery_ranking</a>() -> GalleryRanking</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The order of the gallery's items that a platform admin chose, with
its weights, or the defaults while none was chosen: `newest`, a
half-life of 7 days and a random share of 0.2. `updated_at` and
`updated_by` are null until a setting is stored. It asks
`admin.access`.

Refusals:

- `forbidden` (403): the caller is not the platform admin.
- `authorizer_unavailable` (503): the authorizer gave no answer.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.get_gallery_ranking()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L79-L144">put_gallery_ranking</a>(...) -> GalleryRanking</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.review import PutGalleryRankingRequestAlgorithm

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.put_gallery_ranking(
    algorithm=PutGalleryRankingRequestAlgorithm.POPULAR_RANDOM,
    half_life_days=7,
    random_share=0.2,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**algorithm:** `PutGalleryRankingRequestAlgorithm` 
    
</dd>
</dl>

<dl>
<dd>

**half_life_days:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**random_share:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L146-L206">list_listings</a>(...) -> ListListingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One state's listings for the review: the waiting ones oldest first,
the listed ones with the featured picks first, the declined and
removed ones newest decided first. Each carries the app, its owner,
the current picture and the approved one, whether the release
changed since approval, the open reports and the history. It asks
`admin.access`.

Refusals:

- `invalid_request` (400): a parameter is wrong; `details.field` names it.
- `forbidden` (403): the caller is not the platform admin.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.list_listings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**state:** `typing.Optional[ListListingsRequestState]` — The state to list, `pending` by default.
    
</dd>
</dl>

<dl>
<dd>

**changed:** `typing.Optional[bool]` — `true` keeps the listed apps whose release changed since approval.
    
</dd>
</dl>

<dl>
<dd>

**reported:** `typing.Optional[bool]` — `true` keeps the apps with an open report.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The next page, from `next_cursor`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows a page carries, 20 by default and at most 50.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L208-L285">decide_listing</a>(...) -> ListingItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.review import DecisionGround, DecisionOutcome, DecisionReason

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.decide_listing(
    app_id="app_id",
    explanation="The line names the street but not what the site is for. Say what a visitor can do there.",
    ground=DecisionGround.GALLERY_RULES,
    outcome=DecisionOutcome.DECLINE,
    reason=DecisionReason.SUMMARY_UNCLEAR,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — The app's id or slug.
    
</dd>
</dl>

<dl>
<dd>

**outcome:** `DecisionOutcome` 
    
</dd>
</dl>

<dl>
<dd>

**explanation:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ground:** `typing.Optional[DecisionGround]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[DecisionReason]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L287-L330">feature_listing</a>(...) -> ListingItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A platform admin makes a listed app one of the gallery's picks, or
takes it out of them. It asks `admin.access`.

Refusals:

- `invalid_request` (400): `featured` is missing.
- `forbidden` (403): the caller is not the platform admin.
- `app_not_found` (404): no app has the id.
- `listing_not_found` (404): the app has no listing.
- `listing_state_conflict` (409): the listing is not listed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.feature_listing(
    app_id="app_id",
    featured=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — The app's id or slug.
    
</dd>
</dl>

<dl>
<dd>

**featured:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L332-L369">lookup_app</a>(...) -> LookupAppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The app an address on the apps domain serves, with its owner, its
listing's state and its open reports, so a platform admin can pause
a site an authority names by its address. It asks `admin.access`.

Refusals:

- `invalid_request` (400): the address is not on the apps domain.
- `forbidden` (403): the caller is not the platform admin.
- `app_not_found` (404): no app serves the address.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.lookup_app(
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**address:** `str` — The address, with or without `https://`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L371-L423">list_reports</a>(...) -> ListReportsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The reports for the review: the open ones with those about harm to
children or a threat to someone's life or safety first, then oldest
first; the closed ones newest decided first. Each carries the
reporter's words and contact, the app the address serves with its
owner and listing state, the decision, the notices it caused, and
the app's other reports. It asks `admin.access`.

Refusals:

- `invalid_request` (400): a parameter is wrong; `details.field` names it.
- `forbidden` (403): the caller is not the platform admin.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.list_reports()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**state:** `typing.Optional[ListReportsRequestState]` — `open` by default, or `closed`.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The next page, from `next_cursor`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows a page carries, 20 by default and at most 50.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L425-L510">decide_report</a>(...) -> ReportItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.review import DecideReportRequestAction, DecideReportRequestGround

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The report's reference, `rpt_` and 26 characters.
    
</dd>
</dl>

<dl>
<dd>

**action:** `DecideReportRequestAction` 
    
</dd>
</dl>

<dl>
<dd>

**escalated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**explanation:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ground:** `typing.Optional[DecideReportRequestGround]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**to_reporter:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L512-L572">pause_app</a>(...) -> MeasureResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MeasureGround
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.pause_app(
    id="id",
    explanation="A removal order of the Bundeskriminalamt names this site.",
    ground=MeasureGround.LAW,
    reason="removal_order",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The app's id or slug.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Measure` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L574-L611">resume_app</a>(...) -> MeasureResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lifts the platform's pause: the site serves again, or stays
unpublished when its owner had unpublished it before the pause. An
app the platform has not paused is answered as it is. It asks
`admin.access`.

Refusals:

- `forbidden` (403): the caller is not the platform admin.
- `app_not_found` (404): no app has the id or slug.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.resume_app(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The app's id or slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.review.<a href="src/fern/review/client.py#L613-L672">takedown_app</a>(...) -> MeasureResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Takes an app down: it stops serving at once, its slug is reserved
for good, its listing goes, and its last version and repository are
kept unserved for six months before they are deleted. The owner
gets the statement of reasons. It asks `admin.access`.

Refusals:

- `invalid_request` (400): a field is wrong; `details.field` names it.
- `forbidden` (403): the caller is not the platform admin.
- `app_not_found` (404): no app has the id or slug.
- `app_deleting` (409): the app is being deleted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MeasureGround
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.review.takedown_app(
    id="id",
    explanation="explanation",
    ground=MeasureGround.GALLERY_RULES,
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The app's id or slug.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Measure` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## deploys
<details><summary><code>client.deploys.<a href="src/fern/deploys/client.py#L28-L62">list_deploys</a>(...) -> DeployList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers every deploy of the app, newest first, each with its components, in
one answer without pages.

Refusals:

- `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deploys.list_deploys(
    slug="hello-20417",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deploys.<a href="src/fern/deploys/client.py#L64-L102">get_app_deploy</a>(...) -> Deploy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers one deploy of the app by its full id.

Refusals:

- `not_found` (404): the id is not a UUID, names no deploy, or names a deploy of another app. `details.deploy_id` names the id.
- `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deploys.get_app_deploy(
    slug="hello-20417",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — The deploy's id, a UUID in full.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deploys.<a href="src/fern/deploys/client.py#L104-L162">get_deploy_thumbnail</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers a screenshot of the deploy's front page as WebP, 1280 by 800
pixels, or 640 by 400 with `width=640`. The deploy's `thumbnail` member
names this path once the screenshot is taken, a moment after the
deploy is ready.

With a bearer, it is any read of the app: the slug is among the apps of
the account or organization the token acts in, and `app.read` decides,
so the owner reads the screenshot of a private or unpublished app.
Without one, nobody is asked: the slug is among every account's apps,
and the screenshot is answered only while the address the deploy serves
is `public` or `unlisted` and the app is published, the way the
address itself is served. Reads without a bearer are limited to 120 a
minute from one address.

With a bearer the answer is `Cache-Control: private, max-age=86400`;
without one, `public, max-age=3600`, so an address made private stops
being served from a shared cache within the hour. The `ETag` names
when the screenshot was taken: a screenshot taken again, after the
capture improves, answers a new `ETag` at the same path, and the old
one is answered until the new one is ready.

Refusals:

- `invalid_request` (400): `width` is neither `640` nor `1280`. `details.field` is `width`.
- `app_not_found` (404): the slug or id names no app, an app the caller may not read, or, without a bearer, an app that is private, unpublished, or whose deploy's address is private. The answers are the same, so the route tells no one that an app exists.
- `thumbnail_not_found` (404): the id names no deploy of the app, or the deploy has no screenshot. `details.deploy_id` names the id, and `details.thumbnail_status` and `details.reason` say why when the deploy exists.
- `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
- `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.deploys.get_deploy_thumbnail(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — The deploy's id, a UUID in full.
    
</dd>
</dl>

<dl>
<dd>

**width:** `typing.Optional[int]` — The image's width, `1280` or `640`; 1280 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deploys.<a href="src/fern/deploys/client.py#L164-L198">get_deploy</a>(...) -> Deploy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers one deploy by its full id, without the slug of its app, when the
app is the caller's to read.

Refusals:

- `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deploys.get_deploy(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The deploy's id, a UUID in full.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deploys.<a href="src/fern/deploys/client.py#L200-L246">get_deploy_app</a>(...) -> OpenApp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the app a deploy belongs to: its id, slug, name and address
now (`OpenApp`). A copy that kept a deploy and the slug its app had
then, such as a shared conversation's from before records kept an
app's id, reads the app's current address by it after a rename.

With a bearer it answers a deploy of an app the caller may read, as
the read of a deploy does. Without one it answers only a deploy of an
app anyone with its address may open, public or unlisted and
published, among every account's apps. Reads without a bearer are
limited to 120 a minute from one address, counted with those of an
app without a bearer and of an app's pictures, and no cache keeps
the answer.

Refusals:

- `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account or of an app the caller may not read; without a bearer, also a deploy of an app that is private or unpublished. `details.deploy_id` names the id. Each answers the same, so the route tells no one a private app exists.
- `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
- `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deploys.get_deploy_app(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The deploy's id, a UUID in full.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## logs
<details><summary><code>client.logs.<a href="src/fern/logs/client.py#L28-L113">get_app_deploy_logs</a>(...) -> LogLine</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the build log of one deploy of the app, in one of two forms chosen
by `Accept`.

Without `text/event-stream` in `Accept`, the answer is the stored log as
`application/x-ndjson`: one JSON object per line, the lines of every
component merged in the order of their time. It is what has been stored so
far and it ends there, whether or not the deploy is still building.

With `text/event-stream` in `Accept`, the answer is a stream of server-sent
events: one event per line, a `: heartbeat` comment every 15 seconds of
silence, and a last event named `end`.

With `follow=1` the stream stays open while the deploy waits or builds and
ends when it leaves building. Without it, the stream sends the stored lines
and ends with the deploy's status as it is at that moment.

Refusals:

- `id_too_short` (400): the id is a prefix of fewer than 8 hexadecimal digits. `details.deploy_id` names it and `details.min` is the least number of digits.
- `not_found` (404): the id or prefix names no one deploy of the app, or is not hexadecimal. `details.deploy_id` names it.
- `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
- `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.
- `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.logs.get_app_deploy_logs(
    slug="hello-20417",
    id="123e4567",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — The deploy's id, or a prefix of it of at least 8 hexadecimal digits, hyphens ignored, that names one deploy of the app. A shorter prefix of hexadecimal digits answers `id_too_short`; a prefix two deploys share answers `not_found`.
    
</dd>
</dl>

<dl>
<dd>

**component:** `typing.Optional[str]` — The name of one component of the deploy. Without it the log of every component is answered.
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[int]` — A line's `seq`. Only the lines after it are answered, in every component the answer covers.
    
</dd>
</dl>

<dl>
<dd>

**follow:** `typing.Optional[GetAppDeployLogsRequestFollow]` — `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.
    
</dd>
</dl>

<dl>
<dd>

**last_event_id:** `typing.Optional[str]` — Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.logs.<a href="src/fern/logs/client.py#L115-L197">get_deploy_logs</a>(...) -> LogLine</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the build log of one deploy by its full id, without the slug of its
app, when the app is the caller's to read. Each deploy names this route in
its `logs_url`.

The two forms, the parameters and the refusals are those of the route under
the app. The one difference is that this route takes the full id and no
prefix.

Without `text/event-stream` in `Accept`, the answer is the stored log as
`application/x-ndjson`: one JSON object per line, the lines of every
component merged in the order of their time. It is what has been stored so
far and it ends there, whether or not the deploy is still building.

With `text/event-stream` in `Accept`, the answer is a stream of server-sent
events: one event per line, a `: heartbeat` comment every 15 seconds of
silence, and a last event named `end`.

With `follow=1` the stream stays open while the deploy waits or builds and
ends when it leaves building. Without it, the stream sends the stored lines
and ends with the deploy's status as it is at that moment.

Refusals:

- `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.
- `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
- `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.logs.get_deploy_logs(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The deploy's id, a UUID in full.
    
</dd>
</dl>

<dl>
<dd>

**component:** `typing.Optional[str]` — The name of one component of the deploy. Without it the log of every component is answered.
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[int]` — A line's `seq`. Only the lines after it are answered, in every component the answer covers.
    
</dd>
</dl>

<dl>
<dd>

**follow:** `typing.Optional[GetDeployLogsRequestFollow]` — `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.
    
</dd>
</dl>

<dl>
<dd>

**last_event_id:** `typing.Optional[str]` — Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## gallery
<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L36-L81">get_listing</a>(...) -> Listing</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gallery.get_listing(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L83-L162">ask_for_the_gallery</a>(...) -> Listing</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.gallery import AskForTheGalleryRequestCategory

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gallery.ask_for_the_gallery(
    slug="slug",
    category=AskForTheGalleryRequestCategory.BUSINESS,
    summary="Bread, cakes and opening hours of a bakery in Ottensen.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id.
    
</dd>
</dl>

<dl>
<dd>

**category:** `AskForTheGalleryRequestCategory` 
    
</dd>
</dl>

<dl>
<dd>

**summary:** `str` — One line, no web address.
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` — The name the card shows, or null for none.
    
</dd>
</dl>

<dl>
<dd>

**note:** `typing.Optional[str]` — A note to the reviewer, for another look after a removal.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L164-L203">withdraw_from_the_gallery</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gallery.withdraw_from_the_gallery(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L205-L262">read_gallery</a>(...) -> GalleryPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gallery.read_gallery()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `typing.Optional[ReadGalleryRequestCategory]` — One category, or none for all.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The next page, from `next_cursor`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Cards a page carries besides the picks, 24 by default and at most 48.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L264-L300">read_gallery_app</a>(...) -> GalleryCard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One shown listing's card, signed out, for its page. An app that is
not shown answers one 404 whatever the reason, so the answer never
says why.

Refusals:

- `listing_not_found` (404): the app is not in the gallery.
- `rate_limited` (429): more than 120 reads a minute came from one address.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gallery.read_gallery_app(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gallery.<a href="src/fern/gallery/client.py#L302-L388">file_report</a>(...) -> FileReportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.gallery import FileReportRequestKind, FileReportRequestReason

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**address:** `str` — An https address on the apps domain.
    
</dd>
</dl>

<dl>
<dd>

**explanation:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**good_faith:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `FileReportRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `FileReportRequestReason` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**law:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## releases
<details><summary><code>client.releases.<a href="src/fern/releases/client.py#L27-L64">list_releases</a>(...) -> ReleaseList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers every release of the app, newest first, in one answer without
pages.

A release is recorded when a tag that starts with `v` is pushed to the app's
repository.

Refusals:

- `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.releases.list_releases(
    slug="hello-20417",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.releases.<a href="src/fern/releases/client.py#L66-L110">get_release</a>(...) -> ReleaseDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers one release of the app by its tag, with the deploys it names in
full.

`source_deploy` is the preview of its commit, and `deploy` is the deploy that
serves it. Each of the two is absent until the release has one.

Refusals:

- `release_not_found` (404): the app has no release for the tag. `details.tag` names the tag.
- `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.releases.get_release(
    slug="hello-20417",
    tag="v1.0.0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The app's slug or its id, among the apps of the account or organization the token acts in.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `str` — The release's tag, as it was pushed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

