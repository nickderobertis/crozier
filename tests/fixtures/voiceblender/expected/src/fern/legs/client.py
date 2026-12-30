

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.amd_params import AmdParams
from ..types.answer_leg_stream import AnswerLegStream
from ..types.create_leg_stream import CreateLegStream
from ..types.leg import Leg
from ..types.leg_stream_view import LegStreamView
from ..types.live_kit_params import LiveKitParams
from ..types.recording_request_storage import RecordingRequestStorage
from ..types.sip_auth import SipAuth
from ..types.siprec_session_view import SiprecSessionView
from ..types.status_response import StatusResponse
from ..types.stt_request_provider import SttRequestProvider
from ..types.tts_request_provider import TtsRequestProvider
from .raw_client import AsyncRawLegsClient, RawLegsClient
from .types.add_leg_stream_request_content import AddLegStreamRequestContent
from .types.add_leg_stream_request_direction import AddLegStreamRequestDirection
from .types.answer_leg_request_codec import AnswerLegRequestCodec
from .types.create_leg_request_codecs_item import CreateLegRequestCodecsItem
from .types.create_leg_request_sample_format import CreateLegRequestSampleFormat
from .types.create_leg_request_type import CreateLegRequestType
from .types.create_leg_request_wire_format import CreateLegRequestWireFormat
from .types.delete_leg_request_reason import DeleteLegRequestReason
from .types.early_media_leg_request_codec import EarlyMediaLegRequestCodec


OMIT = typing.cast(typing.Any, ...)


class LegsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLegsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLegsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLegsClient
        """
        return self._raw_client

    def list_legs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Leg]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Leg]
            Array of legs

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.list_legs()
        """
        _response = self._raw_client.list_legs(request_options=request_options)
        return _response.data

    def create_leg(
        self,
        *,
        type: CreateLegRequestType,
        to: typing.Optional[str] = OMIT,
        uri: typing.Optional[str] = OMIT,
        from_: typing.Optional[str] = OMIT,
        outbound_proxy: typing.Optional[str] = OMIT,
        privacy: typing.Optional[str] = OMIT,
        ring_timeout: typing.Optional[int] = OMIT,
        max_duration: typing.Optional[int] = OMIT,
        codecs: typing.Optional[typing.Sequence[CreateLegRequestCodecsItem]] = OMIT,
        headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        auth: typing.Optional[SipAuth] = OMIT,
        webhook_url: typing.Optional[str] = OMIT,
        webhook_secret: typing.Optional[str] = OMIT,
        amd: typing.Optional[AmdParams] = OMIT,
        accept_dtmf: typing.Optional[bool] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        speech_detection: typing.Optional[bool] = OMIT,
        rtt: typing.Optional[bool] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        streams: typing.Optional[typing.Sequence[CreateLegStream]] = OMIT,
        url: typing.Optional[str] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        wire_format: typing.Optional[CreateLegRequestWireFormat] = OMIT,
        sample_format: typing.Optional[CreateLegRequestSampleFormat] = OMIT,
        livekit: typing.Optional[LiveKitParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leg:
        """
        Originate a new outbound leg. The `type` field selects the transport: `sip` originates a SIP INVITE; `whatsapp` originates a WhatsApp call through Meta; `websocket` dials a remote WebSocket endpoint (audio is PCM in either binary or `json_base64` framing, with bidirectional text and caller-supplied X-/P- headers). For `sip` legs, `outbound_proxy` sets the next hop for this INVITE as a loose `Route` header, leaving the Request-URI unchanged. It outranks the matched trunk's `outbound_proxy` and `SIP_OUTBOUND_PROXY`; a `to` that resolves to an AOR registered to this server outranks all three and is delivered to the bound contact.

        Parameters
        ----------
        type : CreateLegRequestType
            Leg type

        to : typing.Optional[str]
            Destination. For sip legs, a SIP URI (e.g. "sip:alice@example.com"); a "sips:" URI or a ";transport=tls" param sends the INVITE over TLS, and ";transport=tcp" over TCP. For whatsapp legs, an E.164 phone number (with or without '+').

        uri : typing.Optional[str]
            Deprecated alias for `to` (sip legs only). Prefer `to`.

        from_ : typing.Optional[str]
            Caller ID. A bare user-part (e.g. "+15551234567", "alice") sets the user of the SIP From header. A full SIP URI (e.g. "sip:alice@pbx.example.com") sets both the user and the host; otherwise the host comes from the matched trunk's AOR realm, falling back to SIP_DOMAIN.

        outbound_proxy : typing.Optional[str]
            Next-hop SIP proxy for this INVITE, attached as a loose "Route" header (the Request-URI is left unchanged). Overrides the matched trunk's outbound_proxy and SIP_OUTBOUND_PROXY. Ignored when "to" resolves to an AOR registered to this server, which is delivered to the registered contact instead. SIP legs only.

        privacy : typing.Optional[str]
            SIP Privacy header value (e.g. "id", "none")

        ring_timeout : typing.Optional[int]
            Seconds to wait for answer; 0 = no timeout

        max_duration : typing.Optional[int]
            Maximum call duration in seconds after connect. Automatically hung up when reached. 0 or omitted = no limit.

        codecs : typing.Optional[typing.Sequence[CreateLegRequestCodecsItem]]
            Codec preference order (sip legs only)

        headers : typing.Optional[typing.Dict[str, str]]
            Custom headers to include in the outbound INVITE (sip/whatsapp) or the WebSocket upgrade request (websocket)

        room_id : typing.Optional[str]
            Room ID to auto-add the leg to once media is ready (early_media or connected). If the room does not exist, it is automatically created.

        auth : typing.Optional[SipAuth]
            Digest auth credentials. Required for whatsapp legs (Meta-issued password; username defaults to `from` with '+' stripped). Optional for sip legs (sipgo retries on 401/407 challenge).

        webhook_url : typing.Optional[str]
            Route all events for this leg exclusively to this URL instead of global webhooks.

        webhook_secret : typing.Optional[str]
            HMAC-SHA256 signing secret for the per-leg webhook.

        amd : typing.Optional[AmdParams]
            Enable Answering Machine Detection on outbound calls. Include the object (even empty) to enable with defaults; omit to disable.

        accept_dtmf : typing.Optional[bool]
            If false, this leg will not receive DTMF digits broadcast from other legs in the same room. Defaults to true.

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events for this leg. Use to filter the WebSocket event stream by app.

        speech_detection : typing.Optional[bool]
            If true, emit speaking.started and speaking.stopped events for this leg. If false, suppress them. Omit to use the server default (SPEECH_DETECTION_ENABLED env var, default false).

        rtt : typing.Optional[bool]
            For sip legs: offer Real-Time Text (ITU-T T.140 over RTP per RFC 4103) alongside audio. For websocket legs: enable the bidirectional text-message channel. Default: false.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited).

        streams : typing.Optional[typing.Sequence[CreateLegStream]]
            SIP outbound only. Extra m=audio sections to offer alongside the call's primary bidirectional audio, so a multi-stream call is established by the first INVITE instead of a follow-up re-INVITE. Each entry binds its own RTP port and may be mixed into its own room. To add a stream to a call that is already up, use POST /v1/legs/{id}/streams instead.

        url : typing.Optional[str]
            WebSocket target URL (ws:// or wss://) for outbound websocket legs. Required when type=websocket.

        sample_rate : typing.Optional[int]
            PCM sample rate for websocket legs. The room's mixer automatically resamples between this and the room rate.

        wire_format : typing.Optional[CreateLegRequestWireFormat]
            Audio framing for websocket legs. `binary` ships raw PCM as WebSocket binary frames; `json_base64` wraps PCM as `{"type":"audio","audio":"<base64>"}` text frames (browser-friendly).

        sample_format : typing.Optional[CreateLegRequestSampleFormat]
            On-the-wire PCM sample encoding for websocket legs. v1 only supports `s16le`.

        livekit : typing.Optional[LiveKitParams]
            LiveKit room join parameters (only used when type=livekit_room).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Leg created

        Examples
        --------
        from fern.legs import CreateLegRequestType

        from fern import FernApi

        client = FernApi()
        client.legs.create_leg(
            type=CreateLegRequestType.SIP,
        )
        """
        _response = self._raw_client.create_leg(
            type=type,
            to=to,
            uri=uri,
            from_=from_,
            outbound_proxy=outbound_proxy,
            privacy=privacy,
            ring_timeout=ring_timeout,
            max_duration=max_duration,
            codecs=codecs,
            headers=headers,
            room_id=room_id,
            auth=auth,
            webhook_url=webhook_url,
            webhook_secret=webhook_secret,
            amd=amd,
            accept_dtmf=accept_dtmf,
            app_id=app_id,
            speech_detection=speech_detection,
            rtt=rtt,
            custom_data=custom_data,
            streams=streams,
            url=url,
            sample_rate=sample_rate,
            wire_format=wire_format,
            sample_format=sample_format,
            livekit=livekit,
            request_options=request_options,
        )
        return _response.data

    def ws_leg(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Upgrades the HTTP request to a WebSocket and creates a `websocket_in` leg. Query parameters: `sample_rate` (8000/16000/24000/48000; default 16000); `wire_format` (`binary` default, or `json_base64`); `sample_format` (`s16le` only in v1); `room_id` to auto-add the leg to a room; `app_id` for event filtering; `rtt=true` to enable the bidirectional text channel; `webhook_url`/`webhook_secret` for per-leg event routing. X-* and P-* request headers (plus Authorization) are captured into the leg's `headers` map and surfaced on `leg.ringing` and in `LegView`. The leg goes straight to `connected` (no ringing/answer flow). Audio frames carry PCM16-LE mono at `sample_rate`; with `wire_format=binary` each WebSocket binary frame is exactly one 20ms PCM frame, with `json_base64` the same payload is wrapped as `{"type":"audio","audio":"<base64>"}`. Text and control messages always use JSON text frames: `{"type":"text","text":...}`, `{"type":"ping","event_id":N}`/`{"type":"pong","event_id":N}`, and `{"type":"hangup"}` to terminate from the peer side.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.ws_leg()
        """
        _response = self._raw_client.ws_leg(request_options=request_options)
        return _response.data

    def moq_leg(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Actual HTTP method: `CONNECT`** (HTTP/3 extended-CONNECT for WebTransport). OpenAPI 3.1 does not define `connect` as a path-item method, so this operation is documented under `post` with an `x-actual-method: CONNECT` extension. Standard HTTP clients (e.g. `curl -X POST`) will receive `405 Method Not Allowed` — use a WebTransport-capable HTTP/3 client.

        **Experimental / PoC.** Upgrades an HTTP/3 extended-CONNECT request to a WebTransport session and creates an inbound MoQ leg. Reachable only over HTTP/3 on the MoQ listener (not on the regular HTTP/1.1 chi listener). Requires `MOQ_ENABLED=true` plus `MOQ_TLS_CERT_FILE` and `MOQ_TLS_KEY_FILE`. Speaks IETF draft-11 of moq-transport (via `mengelbart/moqtransport`); browser interop with draft-16 clients (moqtail, moq.dev) is not expected to work. Media is bidirectional within a single MoQ session per leg: the server publishes namespace `mix`/track `audio` (downlink, room mix) and subscribes to namespace `mic`/track `audio` (uplink, leg mic). Audio is Opus framed one frame per MoQ Object (LOC-style) at 48 kHz mono, 20 ms frames. Query parameters: `sample_rate` (only `48000` is accepted — the encoder/decoder are hard-wired to 48 kHz; default 48000); `room_id` to auto-add the leg to a room; `app_id` for event filtering; `webhook_url`/`webhook_secret` for per-leg event routing. X-* and P-* request headers (plus Authorization) are captured into the leg's `headers` map and surfaced on `LegView`. The leg goes straight to `connected` (no ringing/answer flow); no DTMF, no RTT, and event parity is limited to `leg.connected` / `leg.disconnected`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.moq_leg()
        """
        _response = self._raw_client.moq_leg(request_options=request_options)
        return _response.data

    def get_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Leg details

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.get_leg(
            id="id",
        )
        """
        _response = self._raw_client.get_leg(id, request_options=request_options)
        return _response.data

    def delete_leg(
        self,
        id: str,
        *,
        reason: typing.Optional[DeleteLegRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Validates the leg exists and queues a hangup. The HTTP call returns 202 as soon as the leg is found; the SIP work and cleanup run in the background, and the eventual disconnection is observed via the `leg.disconnected` event.

        Without a request body the legacy behavior is preserved: SIP BYE on connected legs (`cdr.reason: "api_hangup"`), or dialog cancel on unanswered inbound legs (`cdr.reason: "caller_cancel"`).

        With `{"reason": "<value>"}` and an unanswered SIP inbound leg (state `ringing` or `early_media`), VoiceBlender sends a final non-2xx response instead of BYE/cancel: `busy`→486, `declined`/`rejected`→603, `unavailable`→480, `not_found`→404, `forbidden`→403, `server_error`→500. The reason value is passed through to `leg.disconnected`'s `cdr.reason`.

        For connected legs the request body is ignored.

        Parameters
        ----------
        id : str
            Leg ID

        reason : typing.Optional[DeleteLegRequestReason]
            Disconnect reason. Only honored for unanswered SIP inbound legs (state `ringing` or `early_media`); on connected legs the body is ignored and the leg is hung up with the legacy `api_hangup` reason. The value flows through to `leg.disconnected`'s `cdr.reason` and selects the SIP final response: `busy`→486, `declined`/`rejected`→603, `unavailable`→480, `not_found`→404, `forbidden`→403, `server_error`→500.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.delete_leg(
            id="id",
        )
        """
        _response = self._raw_client.delete_leg(id, reason=reason, request_options=request_options)
        return _response.data

    def answer_leg(
        self,
        id: str,
        *,
        speech_detection: typing.Optional[bool] = OMIT,
        codec: typing.Optional[AnswerLegRequestCodec] = OMIT,
        streams: typing.Optional[typing.Sequence[AnswerLegStream]] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Signals the inbound-call goroutine to send 200 OK. The HTTP call returns 202 immediately; the actual SIP 200 OK is sent in the background, and the leg's transition is observed via `leg.connected`. Pre-condition failures (wrong state, unknown codec) still return 4xx synchronously. When the caller offers several m=audio sections they are all accepted; `streams` optionally routes each accepted stream beyond the primary into its own room, applied once the answer is negotiated.

        Parameters
        ----------
        id : str
            Leg ID

        speech_detection : typing.Optional[bool]
            If true, emit speaking.started and speaking.stopped events for this leg. If false, suppress them. Omit to use the server default (SPEECH_DETECTION_ENABLED env var, default false).

        codec : typing.Optional[AnswerLegRequestCodec]
            Explicit codec for the answer SDP. Must appear in the remote offer's offered_codecs list. Omit to use the server's default preference order.

        streams : typing.Optional[typing.Sequence[AnswerLegStream]]
            Rooms for the caller's additional audio streams, applied once the answer is negotiated. Positional: entry i addresses the i-th accepted stream beyond the primary, in m-line order — the caller's offer decides how many exist, so an entry with no matching stream is ignored. Use POST /v1/legs/{id}/streams/{streamId}/room to re-route a stream later.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.answer_leg(
            id="id",
        )
        """
        _response = self._raw_client.answer_leg(
            id,
            speech_detection=speech_detection,
            codec=codec,
            streams=streams,
            custom_data=custom_data,
            request_options=request_options,
        )
        return _response.data

    def ring_leg(
        self,
        id: str,
        *,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Queues a SIP 180 Ringing provisional response with no SDP. Use when `SIP_AUTO_RINGING=false` (the default) and you want to indicate alerting before deciding to early-media or answer. Idempotent: each call emits another 180 — receivers tolerate re-sends. The HTTP call returns 202 as soon as the request is validated; SIP-level send failures surface as `leg.command_failed` with `command="ring"`.

        Parameters
        ----------
        id : str
            Leg ID

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.ring_leg(
            id="id",
        )
        """
        _response = self._raw_client.ring_leg(id, custom_data=custom_data, request_options=request_options)
        return _response.data

    def challenge_leg(
        self,
        id: str,
        *,
        realm: str,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        ha1: typing.Optional[str] = OMIT,
        algorithm: typing.Optional[str] = OMIT,
        qop: typing.Optional[typing.Sequence[str]] = OMIT,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends a SIP 401 Unauthorized carrying a `WWW-Authenticate` digest challenge on an unanswered inbound INVITE. The current leg is torn down (a `leg.disconnected` with `reason="challenged"` is published); the UAC's credentialed re-INVITE arrives as a new inbound call surfaced via `leg.ringing` with `authenticated=true` once VoiceBlender verifies the response against the supplied credential. Provide either `password` or `ha1`. An invalid retry is answered with 403 Forbidden and never surfaced.

        Parameters
        ----------
        id : str
            Leg ID

        realm : str

        username : typing.Optional[str]

        password : typing.Optional[str]

        ha1 : typing.Optional[str]

        algorithm : typing.Optional[str]

        qop : typing.Optional[typing.Sequence[str]]

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.challenge_leg(
            id="id",
            realm="realm",
        )
        """
        _response = self._raw_client.challenge_leg(
            id,
            realm=realm,
            username=username,
            password=password,
            ha1=ha1,
            algorithm=algorithm,
            qop=qop,
            max_expires=max_expires,
            request_options=request_options,
        )
        return _response.data

    def early_media_leg(
        self,
        id: str,
        *,
        codec: typing.Optional[EarlyMediaLegRequestCodec] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Queues a SIP 183 Session Progress with SDP and the RTP/codec setup. The HTTP call returns 202 as soon as the request is validated; the leg transitions to `early_media` state asynchronously, observable via `leg.early_media`. Setup failures surface as `leg.command_failed` with `command="early_media"`.

        Parameters
        ----------
        id : str
            Leg ID

        codec : typing.Optional[EarlyMediaLegRequestCodec]
            Explicit codec for the 183 Session Progress SDP. Must appear in the remote offer's offered_codecs list. Omit to use the server's default preference order.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.early_media_leg(
            id="id",
        )
        """
        _response = self._raw_client.early_media_leg(
            id, codec=codec, custom_data=custom_data, request_options=request_options
        )
        return _response.data

    def mute_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        A muted leg's audio is excluded from the room mix and speaking events are suppressed. Taps (recording/STT) still receive the muted leg's own audio.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg muted

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.mute_leg(
            id="id",
        )
        """
        _response = self._raw_client.mute_leg(id, request_options=request_options)
        return _response.data

    def unmute_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg unmuted

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.unmute_leg(
            id="id",
        )
        """
        _response = self._raw_client.unmute_leg(id, request_options=request_options)
        return _response.data

    def deaf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        A deaf leg stops receiving the room mix. Its own audio is still contributed to the mix and still reaches taps (recording/STT) unless it is also muted.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg deafened

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.deaf_leg(
            id="id",
        )
        """
        _response = self._raw_client.deaf_leg(id, request_options=request_options)
        return _response.data

    def undeaf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg undeafened

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.undeaf_leg(
            id="id",
        )
        """
        _response = self._raw_client.undeaf_leg(id, request_options=request_options)
        return _response.data

    def hold_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queues a re-INVITE with `sendonly` SDP direction. The HTTP call returns 202 as soon as the leg is validated; the re-INVITE is sent in the background and success surfaces as `leg.hold`. Failures surface as `leg.command_failed` with `command="hold"`. The RTP timeout is paused while held, and a 2-hour auto-hangup timer starts.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.hold_leg(
            id="id",
        )
        """
        _response = self._raw_client.hold_leg(id, request_options=request_options)
        return _response.data

    def unhold_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queues a re-INVITE with `sendrecv` SDP direction. The HTTP call returns 202; success surfaces as `leg.unhold`, failures as `leg.command_failed` with `command="unhold"`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.unhold_leg(
            id="id",
        )
        """
        _response = self._raw_client.unhold_leg(id, request_options=request_options)
        return _response.data

    def transfer_leg(
        self,
        id: str,
        *,
        target: str,
        replaces_leg_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Asynchronously transfers a SIP leg. The HTTP call returns 202 as soon as the request is validated; the REFER is sent in the background and its outcome is surfaced through `leg.transfer_initiated` / `leg.transfer_progress` / `leg.transfer_completed` / `leg.transfer_failed` events. Blind transfer when `replaces_leg_id` is omitted; attended transfer when present (the named leg's dialog identity is embedded as a Replaces parameter per RFC 3891). On terminal 2xx the leg (and the replaces leg, if any) is hung up automatically.

        Parameters
        ----------
        id : str
            Leg ID

        target : str
            SIP URI to transfer the call to (e.g. "sip:bob@example.com").

        replaces_leg_id : typing.Optional[str]
            ID of an existing connected SIP leg whose dialog should be replaced (attended transfer). Omit for blind transfer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.transfer_leg(
            id="id",
            target="target",
        )
        """
        _response = self._raw_client.transfer_leg(
            id, target=target, replaces_leg_id=replaces_leg_id, request_options=request_options
        )
        return _response.data

    def accept_transfer(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Accepts an inbound transfer surfaced via `leg.transfer_requested` (default app-driven model, `SIP_REFER_AUTO_DIAL=false`). Sends `202 Accepted` to the referrer and a `NOTIFY` sipfrag `100 Trying`, keeping the refer subscription open. `{id}` is the referrer leg (the leg that received the REFER). After accepting, re-bridge as needed and report progress via `.../transfer/progress` and the outcome via `.../transfer/complete`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.accept_transfer(
            id="id",
        )
        """
        _response = self._raw_client.accept_transfer(id, request_options=request_options)
        return _response.data

    def transfer_progress(
        self,
        id: str,
        *,
        status_code: int,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends an interim sipfrag `NOTIFY` (e.g. `180 Ringing`) on an accepted inbound transfer so the referrer's UA reflects real progress. The subscription stays active.

        Parameters
        ----------
        id : str
            Leg ID

        status_code : int

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.transfer_progress(
            id="id",
            status_code=1,
        )
        """
        _response = self._raw_client.transfer_progress(
            id, status_code=status_code, reason=reason, request_options=request_options
        )
        return _response.data

    def complete_transfer(
        self,
        id: str,
        *,
        success: bool,
        status_code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Terminates an accepted inbound transfer with a final sipfrag `NOTIFY` and emits `leg.transfer_completed` (on success) or `leg.transfer_failed`. `success:true` sends `200 OK`; otherwise `status_code`/`reason` (default 500) carry the failure. The referrer leg is left for the app to hang up.

        Parameters
        ----------
        id : str
            Leg ID

        success : bool

        status_code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.complete_transfer(
            id="id",
            success=True,
        )
        """
        _response = self._raw_client.complete_transfer(
            id, success=success, status_code=status_code, reason=reason, request_options=request_options
        )
        return _response.data

    def decline_transfer(
        self,
        id: str,
        *,
        code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Rejects a parked (not-yet-accepted) inbound transfer, replying to the referrer with a non-2xx (`603 Decline` by default; override via `code`/`reason`) and emitting `leg.transfer_failed`.

        Parameters
        ----------
        id : str
            Leg ID

        code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.decline_transfer(
            id="id",
        )
        """
        _response = self._raw_client.decline_transfer(id, code=code, reason=reason, request_options=request_options)
        return _response.data

    def send_dtmf(
        self, id: str, *, digits: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        digits : str
            DTMF digits to send (0-9, *, #)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Digits sent

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.send_dtmf(
            id="id",
            digits="digits",
        )
        """
        _response = self._raw_client.send_dtmf(id, digits=digits, request_options=request_options)
        return _response.data

    def accept_dtmf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Allow this leg to receive DTMF digits broadcast from other legs in the same room. This is the default state for new legs.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            DTMF reception enabled

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.accept_dtmf_leg(
            id="id",
        )
        """
        _response = self._raw_client.accept_dtmf_leg(id, request_options=request_options)
        return _response.data

    def reject_dtmf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Block this leg from receiving DTMF digits broadcast from other legs in the same room. DTMF received from this leg's own far end is still emitted as a leg.dtmf event.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            DTMF reception disabled

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.reject_dtmf_leg(
            id="id",
        )
        """
        _response = self._raw_client.reject_dtmf_leg(id, request_options=request_options)
        return _response.data

    def send_rtt(
        self, id: str, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends UTF-8 text on the leg's RTT (T.140 / RFC 4103) media stream. Requires that the SDP offer/answer agreed on an m=text section with the remote UA. Enable RTT on the server with RTT_ENABLED=true.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            UTF-8 text to send. May be one or more characters and may include T.140 control codes (e.g. backspace U+0008, CR/LF).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Text sent

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.send_rtt(
            id="id",
            text="text",
        )
        """
        _response = self._raw_client.send_rtt(id, text=text, request_options=request_options)
        return _response.data

    def accept_rtt_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Allow this leg to receive RTT text broadcast from other legs in the same room and to emit rtt.received events for incoming text. Default state for new legs.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            RTT reception enabled

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.accept_rtt_leg(
            id="id",
        )
        """
        _response = self._raw_client.accept_rtt_leg(id, request_options=request_options)
        return _response.data

    def reject_rtt_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Block this leg from receiving RTT text broadcast from other legs in the same room and suppress rtt.received events for this leg.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            RTT reception disabled

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.reject_rtt_leg(
            id="id",
        )
        """
        _response = self._raw_client.reject_rtt_leg(id, request_options=request_options)
        return _response.data

    def play_leg(
        self,
        id: str,
        *,
        url: str,
        tone: str,
        mime_type: str,
        repeat: int,
        volume: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        url : str
            URL of the audio file (mutually exclusive with tone)

        tone : str
            Built-in telephone tone name. Format: {country}_{type} or bare {type} (defaults to US). Types: ringback, busy, dial, congestion. Countries: us, gb, de, fr, au, jp, it, in, br, pl, ru. Examples: us_ringback, gb_busy, dial.

        mime_type : str
            MIME type (e.g. audio/wav). Required when using url.

        repeat : int
            Number of times to repeat playback (url only)

        volume : int
            Volume adjustment in dB (-8 to 8)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Playback started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.play_leg(
            id="id",
            url="url",
            tone="tone",
            mime_type="mime_type",
            repeat=1,
            volume=1,
        )
        """
        _response = self._raw_client.play_leg(
            id, url=url, tone=tone, mime_type=mime_type, repeat=repeat, volume=volume, request_options=request_options
        )
        return _response.data

    def stop_play_leg(
        self, id: str, playback_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        playback_id : str
            Playback ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Playback stopped

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.stop_play_leg(
            id="id",
            playback_id="playbackID",
        )
        """
        _response = self._raw_client.stop_play_leg(id, playback_id, request_options=request_options)
        return _response.data

    def volume_play_leg(
        self, id: str, playback_id: str, *, volume: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        playback_id : str
            Playback ID

        volume : int
            Volume adjustment (-8 to 8, ~3dB per step, 0 = unchanged)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Volume updated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.volume_play_leg(
            id="id",
            playback_id="playbackID",
            volume=1,
        )
        """
        _response = self._raw_client.volume_play_leg(id, playback_id, volume=volume, request_options=request_options)
        return _response.data

    def tts_leg(
        self,
        id: str,
        *,
        text: str,
        voice: str,
        model_id: str,
        volume: int,
        language: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        provider: typing.Optional[TtsRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Synthesizes the provided text using the configured TTS provider and plays the audio on the leg. When `TTS_CACHE_ENABLED=true`, identical requests (same text, voice, model, language, and prompt) are stored on disk in `TTS_CACHE_DIR` and persist across restarts, without calling the external provider.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            Text to synthesize

        voice : str
            Provider-specific voice identifier. ElevenLabs: voice name or ID. AWS Polly: voice ID (e.g. Joanna, Matthew). Google Cloud: voice name — either full format (e.g. en-US-Neural2-F) or short name for Gemini models (e.g. Achernar, Kore). Deepgram: model name (e.g. aura-2-asteria-en).

        model_id : str
            Provider-specific model/engine. ElevenLabs: model ID. AWS Polly: engine (standard, neural, long-form, generative; default neural). Google Cloud: model name (e.g. gemini-2.5-pro-tts, chirp3-hd).

        volume : int
            Volume adjustment in dB (-8 to 8)

        language : typing.Optional[str]
            Language code (e.g. "en-US", "pl-pl"). Required for Google Gemini TTS voices that use short names (e.g. Achernar). Auto-extracted from full voice names like en-US-Neural2-F.

        prompt : typing.Optional[str]
            Style/tone instruction for promptable voice models (Google Gemini TTS only). E.g. "Read aloud in a warm, welcoming tone."

        provider : typing.Optional[TtsRequestProvider]
            TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"

        api_key : typing.Optional[str]
            ElevenLabs: API key override (falls back to ELEVENLABS_API_KEY env var). AWS: optional ACCESS_KEY:SECRET_KEY override (falls back to default AWS credential chain). Google Cloud: optional API key override (falls back to Application Default Credentials). Deepgram: API key override (falls back to DEEPGRAM_API_KEY env var).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS playback started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.tts_leg(
            id="id",
            text="text",
            voice="voice",
            model_id="model_id",
            volume=1,
        )
        """
        _response = self._raw_client.tts_leg(
            id,
            text=text,
            voice=voice,
            model_id=model_id,
            volume=volume,
            language=language,
            prompt=prompt,
            provider=provider,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def preflight_tts_leg(
        self,
        id: str,
        *,
        text: str,
        voice: str,
        model_id: str,
        volume: int,
        language: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        provider: typing.Optional[TtsRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Stages a speculative reply. The audio is synthesized and buffered in memory but not played, so that committing it starts playback with no synthesis delay. Intended for the turn-taking loop of a voice agent: start a draft reply on the `eager_end_of_turn` `stt.turn` event, then commit it on `end_of_turn` or discard it on `turn_resumed`. A `tts.staged` event reports when the audio is ready; synthesis failures are reported on `tts.error`. Staged utterances are dropped after `TTS_PREFLIGHT_TTL` or when the leg ends, and at most `TTS_PREFLIGHT_MAX_PER_LEG` may be staged on one leg at a time. Preflight is leg-scoped; use `POST /rooms/{id}/tts` for room announcements.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            Text to synthesize

        voice : str
            Provider-specific voice identifier. ElevenLabs: voice name or ID. AWS Polly: voice ID (e.g. Joanna, Matthew). Google Cloud: voice name — either full format (e.g. en-US-Neural2-F) or short name for Gemini models (e.g. Achernar, Kore). Deepgram: model name (e.g. aura-2-asteria-en).

        model_id : str
            Provider-specific model/engine. ElevenLabs: model ID. AWS Polly: engine (standard, neural, long-form, generative; default neural). Google Cloud: model name (e.g. gemini-2.5-pro-tts, chirp3-hd).

        volume : int
            Volume adjustment in dB (-8 to 8)

        language : typing.Optional[str]
            Language code (e.g. "en-US", "pl-pl"). Required for Google Gemini TTS voices that use short names (e.g. Achernar). Auto-extracted from full voice names like en-US-Neural2-F.

        prompt : typing.Optional[str]
            Style/tone instruction for promptable voice models (Google Gemini TTS only). E.g. "Read aloud in a warm, welcoming tone."

        provider : typing.Optional[TtsRequestProvider]
            TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"

        api_key : typing.Optional[str]
            ElevenLabs: API key override (falls back to ELEVENLABS_API_KEY env var). AWS: optional ACCESS_KEY:SECRET_KEY override (falls back to default AWS credential chain). Google Cloud: optional API key override (falls back to Application Default Credentials). Deepgram: API key override (falls back to DEEPGRAM_API_KEY env var).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS staged

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.preflight_tts_leg(
            id="id",
            text="text",
            voice="voice",
            model_id="model_id",
            volume=1,
        )
        """
        _response = self._raw_client.preflight_tts_leg(
            id,
            text=text,
            voice=voice,
            model_id=model_id,
            volume=volume,
            language=language,
            prompt=prompt,
            provider=provider,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def commit_tts_leg(
        self, id: str, tts_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Starts playback of an utterance staged by the preflight endpoint. Returns immediately, before synthesis has necessarily finished; failure is reported asynchronously on `tts.error`, exactly as for `POST /legs/{id}/tts`. Once committed, stop playback with `DELETE /legs/{id}/play/{playbackID}` using the same `tts_id`.

        Parameters
        ----------
        id : str
            Leg ID

        tts_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS committed; playback starts as soon as the audio is ready

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.commit_tts_leg(
            id="id",
            tts_id="ttsID",
        )
        """
        _response = self._raw_client.commit_tts_leg(id, tts_id, request_options=request_options)
        return _response.data

    def discard_tts_leg(
        self, id: str, tts_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Discards an utterance staged by the preflight endpoint, aborting synthesis if it is still in flight. Already-committed utterances are stopped with `DELETE /legs/{id}/play/{playbackID}` instead.

        Parameters
        ----------
        id : str
            Leg ID

        tts_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Staged TTS discarded

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.discard_tts_leg(
            id="id",
            tts_id="ttsID",
        )
        """
        _response = self._raw_client.discard_tts_leg(id, tts_id, request_options=request_options)
        return _response.data

    def record_leg(
        self,
        id: str,
        *,
        storage: RecordingRequestStorage,
        multi_channel: bool,
        s3bucket: str,
        s3region: str,
        s3endpoint: str,
        s3prefix: str,
        s3access_key: str,
        s3secret_key: str,
        gcs_bucket: str,
        gcs_object_name_prefix: str,
        filename: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        For SIP legs, recording is stereo (left=incoming, right=outgoing). For legs in a room, stereo at 16kHz (left=participant audio, right=mixed-minus-self).

        Parameters
        ----------
        id : str
            Leg ID

        storage : RecordingRequestStorage
            "file" (default) — local disk, "s3" — upload to S3 after recording stops, "gcs" — upload to Google Cloud Storage via the native GCS API (Application Default Credentials / Workload Identity)

        multi_channel : bool
            When true, record each participant to a separate mono WAV file in addition to the full mix. Only applies to room recordings.

        s3bucket : str
            S3 bucket name. Overrides S3_BUCKET env var. Required if env var is not set.

        s3region : str
            AWS region. Overrides S3_REGION env var. Default us-east-1.

        s3endpoint : str
            Custom S3 endpoint (MinIO, etc.). Overrides S3_ENDPOINT env var.

        s3prefix : str
            Key prefix (e.g. recordings/). Overrides S3_PREFIX env var.

        s3access_key : str
            AWS access key ID. Overrides default credential chain.

        s3secret_key : str
            AWS secret access key. Must be set together with s3_access_key.

        gcs_bucket : str
            GCS bucket name. Overrides GCS_BUCKET env var. Required if env var is not set when storage=gcs.

        gcs_object_name_prefix : str
            Object name prefix (e.g. recordings or recordings/). Overrides GCS_OBJECT_NAME_PREFIX env var. A trailing slash is added automatically when missing.

        filename : str
            Optional output basename for the WAV file. A .wav suffix is added when missing. Must be a single path segment (no directories). Dots inside the name are preserved (only a trailing .wav is treated as the extension). Rejected with 409 if the file already exists or another recording is using the same name. When omitted, a timestamped name is generated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording started

        Examples
        --------
        from fern import FernApi, RecordingRequestStorage

        client = FernApi()
        client.legs.record_leg(
            id="id",
            storage=RecordingRequestStorage.FILE,
            multi_channel=True,
            s3bucket="s3_bucket",
            s3region="s3_region",
            s3endpoint="s3_endpoint",
            s3prefix="s3_prefix",
            s3access_key="s3_access_key",
            s3secret_key="s3_secret_key",
            gcs_bucket="gcs_bucket",
            gcs_object_name_prefix="gcs_object_name_prefix",
            filename="filename",
        )
        """
        _response = self._raw_client.record_leg(
            id,
            storage=storage,
            multi_channel=multi_channel,
            s3bucket=s3bucket,
            s3region=s3region,
            s3endpoint=s3endpoint,
            s3prefix=s3prefix,
            s3access_key=s3access_key,
            s3secret_key=s3secret_key,
            gcs_bucket=gcs_bucket,
            gcs_object_name_prefix=gcs_object_name_prefix,
            filename=filename,
            request_options=request_options,
        )
        return _response.data

    def stop_record_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording stopped

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.stop_record_leg(
            id="id",
        )
        """
        _response = self._raw_client.stop_record_leg(id, request_options=request_options)
        return _response.data

    def pause_record_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Replaces incoming audio with silence on the active recording until `/record/resume` is called. The WAV's timeline is preserved (silent gap where audio was paused), so reviewers can see exactly when sensitive data was excluded. Idempotent: calling while already paused returns `status: already_paused`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording paused (or already paused)

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.pause_record_leg(
            id="id",
        )
        """
        _response = self._raw_client.pause_record_leg(id, request_options=request_options)
        return _response.data

    def resume_record_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Resumes writing real audio after a prior `/record/pause`. Idempotent: calling while not paused returns `status: not_paused`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording resumed (or was not paused)

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.resume_record_leg(
            id="id",
        )
        """
        _response = self._raw_client.resume_record_leg(id, request_options=request_options)
        return _response.data

    def stt_leg(
        self,
        id: str,
        *,
        language: str,
        partial: bool,
        provider: typing.Optional[SttRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        keyterms: typing.Optional[typing.Sequence[str]] = OMIT,
        endpointing: typing.Optional[int] = OMIT,
        utterance_end_ms: typing.Optional[int] = OMIT,
        eager_eot_threshold: typing.Optional[float] = OMIT,
        eot_threshold: typing.Optional[float] = OMIT,
        eot_timeout_ms: typing.Optional[int] = OMIT,
        language_hints: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        language : str
            Language code (e.g. "en", "es")

        partial : bool
            Emit partial (non-final) transcripts

        provider : typing.Optional[SttRequestProvider]
            STT provider: "elevenlabs" (default), "deepgram" (/v1/listen), "deepgram_flux" (/v2/listen, conversational turn detection), "azure" or "speechmatics"

        api_key : typing.Optional[str]
            API key override (falls back to ELEVENLABS_API_KEY, DEEPGRAM_API_KEY, AZURE_SPEECH_KEY or SPEECHMATICS_API_KEY env var depending on provider)

        model : typing.Optional[str]
            Provider-specific model. Deepgram: default "nova-3". Deepgram Flux: "flux-general-en" (default) or "flux-general-multi". Speechmatics: "standard" (default) or "enhanced".

        keyterms : typing.Optional[typing.Sequence[str]]
            Terms to boost recognition of (Deepgram, Deepgram Flux, and Speechmatics — where they become additional_vocab).

        endpointing : typing.Optional[int]
            Deepgram: milliseconds of silence before a segment is finalized; 0 disables endpointing. Speechmatics: maps to max_delay, clamped to 700-4000 ms; 0 leaves the provider default.

        utterance_end_ms : typing.Optional[int]
            Deepgram: milliseconds of silence after which an stt.turn event with event=utterance_end is emitted. Deepgram requires interim results for this, which are requested automatically and still suppressed unless partial is true. Speechmatics: milliseconds of silence that close a turn and emit an stt.turn event with event=end_of_turn — default 600, capped at 2000, and 0 disables turn detection.

        eager_eot_threshold : typing.Optional[float]
            Deepgram Flux only: end-of-turn confidence that fires an eager_end_of_turn stt.turn event, enabling speculative generation. Must be between 0.3 and 0.9. When unset, no eager_end_of_turn or turn_resumed events are emitted at all.

        eot_threshold : typing.Optional[float]
            Deepgram Flux only: end-of-turn confidence required to close a turn. Deepgram default 0.7.

        eot_timeout_ms : typing.Optional[int]
            Deepgram Flux only: milliseconds of silence after which a turn is closed regardless of confidence. Deepgram default 5000.

        language_hints : typing.Optional[typing.Sequence[str]]
            Deepgram Flux only: candidate language codes for the "flux-general-multi" model.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            STT started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.stt_leg(
            id="id",
            language="language",
            partial=True,
        )
        """
        _response = self._raw_client.stt_leg(
            id,
            language=language,
            partial=partial,
            provider=provider,
            api_key=api_key,
            model=model,
            keyterms=keyterms,
            endpointing=endpointing,
            utterance_end_ms=utterance_end_ms,
            eager_eot_threshold=eager_eot_threshold,
            eot_threshold=eot_threshold,
            eot_timeout_ms=eot_timeout_ms,
            language_hints=language_hints,
            request_options=request_options,
        )
        return _response.data

    def stop_stt_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            STT stopped

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.stop_stt_leg(
            id="id",
        )
        """
        _response = self._raw_client.stop_stt_leg(id, request_options=request_options)
        return _response.data

    def finalize_stt_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Forces the provider to emit a final transcript for the audio buffered so far while the session keeps running, so a caller that knows the speaker has finished does not have to wait for the provider's own endpointing. Only the `deepgram` and `speechmatics` providers support this; `deepgram_flux`, `azure` and `elevenlabs` answer 501 — /v2/listen has no flush message, and Flux reports turn ends itself on stt.turn. On `speechmatics` the flush also emits an stt.turn end_of_turn event, because it is a forced end of utterance. The flushed transcript arrives on the usual stt.text event with is_final true — a segment containing no speech produces no event at all, so do not block on one.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Final transcript requested

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.finalize_stt_leg(
            id="id",
        )
        """
        _response = self._raw_client.finalize_stt_leg(id, request_options=request_options)
        return _response.data

    def agent_leg_eleven_labs(
        self,
        id: str,
        *,
        agent_id: str,
        first_message: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        dynamic_variables: typing.Optional[typing.Dict[str, str]] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with an ElevenLabs conversational AI agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        agent_id : str
            ElevenLabs agent ID

        first_message : typing.Optional[str]
            Override the agent's first message

        language : typing.Optional[str]
            Language code (e.g. "en", "es")

        dynamic_variables : typing.Optional[typing.Dict[str, str]]
            Key-value pairs passed to the agent as dynamic variables

        api_key : typing.Optional[str]
            API key override (falls back to ELEVENLABS_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.agent_leg_eleven_labs(
            id="id",
            agent_id="agent_id",
        )
        """
        _response = self._raw_client.agent_leg_eleven_labs(
            id,
            agent_id=agent_id,
            first_message=first_message,
            language=language,
            dynamic_variables=dynamic_variables,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_leg_vapi(
        self,
        id: str,
        *,
        assistant_id: str,
        first_message: typing.Optional[str] = OMIT,
        variable_values: typing.Optional[typing.Dict[str, str]] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a VAPI conversational AI agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        assistant_id : str
            VAPI assistant ID

        first_message : typing.Optional[str]
            Override the agent's first message

        variable_values : typing.Optional[typing.Dict[str, str]]
            Key-value pairs passed as VAPI variable values (assistantOverrides.variableValues)

        api_key : typing.Optional[str]
            API key override (falls back to VAPI_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.agent_leg_vapi(
            id="id",
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.agent_leg_vapi(
            id,
            assistant_id=assistant_id,
            first_message=first_message,
            variable_values=variable_values,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_leg_pipecat(
        self, id: str, *, websocket_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a self-hosted Pipecat bot via WebSocket. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        websocket_url : str
            WebSocket URL of the Pipecat bot (e.g. ws://my-bot:8765)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.agent_leg_pipecat(
            id="id",
            websocket_url="websocket_url",
        )
        """
        _response = self._raw_client.agent_leg_pipecat(id, websocket_url=websocket_url, request_options=request_options)
        return _response.data

    def agent_leg_deepgram(
        self,
        id: str,
        *,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        greeting: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a Deepgram Voice Agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        settings : typing.Optional[typing.Dict[str, typing.Any]]
            Full Deepgram agent settings object (agent.listen, agent.think, agent.speak, etc.). When omitted, sensible defaults are used (nova-3 STT, gpt-4o-mini LLM, aura-2-asteria-en TTS).

        greeting : typing.Optional[str]
            Agent greeting message

        language : typing.Optional[str]
            Language code (e.g. "en", "es")

        api_key : typing.Optional[str]
            API key override (falls back to DEEPGRAM_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.agent_leg_deepgram(
            id="id",
        )
        """
        _response = self._raw_client.agent_leg_deepgram(
            id,
            settings=settings,
            greeting=greeting,
            language=language,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_leg_message(
        self, id: str, *, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends a context message or instruction to the running agent. Supported by Deepgram (InjectAgentMessage), Pipecat (TextFrame), and VAPI (control URL). Returns 501 for ElevenLabs.

        Parameters
        ----------
        id : str
            Leg ID

        message : str
            Context or instruction to inject into the running agent session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Message sent

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.agent_leg_message(
            id="id",
            message="message",
        )
        """
        _response = self._raw_client.agent_leg_message(id, message=message, request_options=request_options)
        return _response.data

    def stop_agent_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent stopped

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.stop_agent_leg(
            id="id",
        )
        """
        _response = self._raw_client.stop_agent_leg(id, request_options=request_options)
        return _response.data

    def start_amd_leg(
        self,
        id: str,
        *,
        initial_silence_timeout: typing.Optional[int] = OMIT,
        greeting_duration: typing.Optional[int] = OMIT,
        after_greeting_silence: typing.Optional[int] = OMIT,
        total_analysis_time: typing.Optional[int] = OMIT,
        minimum_word_length: typing.Optional[int] = OMIT,
        beep_timeout: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        initial_silence_timeout : typing.Optional[int]
            Max milliseconds of silence before declaring no_speech

        greeting_duration : typing.Optional[int]
            Speech duration threshold (ms) above which answerer is classified as machine

        after_greeting_silence : typing.Optional[int]
            Silence duration (ms) after initial speech to declare human

        total_analysis_time : typing.Optional[int]
            Max analysis window in milliseconds. A threshold longer than this window suppresses that verdict; a window shorter than all of initial_silence_timeout, greeting_duration and after_greeting_silence is rejected, since the call could only end not_sure.

        minimum_word_length : typing.Optional[int]
            Minimum speech burst duration (ms) to count as a word

        beep_timeout : typing.Optional[int]
            Max time (ms) to wait for the voicemail beep after machine detection. 0 or omitted = disabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            AMD started

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.start_amd_leg(
            id="id",
        )
        """
        _response = self._raw_client.start_amd_leg(
            id,
            initial_silence_timeout=initial_silence_timeout,
            greeting_duration=greeting_duration,
            after_greeting_silence=after_greeting_silence,
            total_analysis_time=total_analysis_time,
            minimum_word_length=minimum_word_length,
            beep_timeout=beep_timeout,
            request_options=request_options,
        )
        return _response.data

    def get_siprec_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SiprecSessionView:
        """
        Returns the RFC 7865 recording metadata of an inbound SIPREC session (leg type `siprec_in`): every recorded participant, every negotiated media stream, and the binding between them. A stream's `a=label` is what ties the m= section to a participant, so the `streams` entries carry both the leg stream ID and the participant identity. The raw metadata document is returned verbatim in `metadata`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiprecSessionView
            Recording session state

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.get_siprec_session(
            id="id",
        )
        """
        _response = self._raw_client.get_siprec_session(id, request_options=request_options)
        return _response.data

    def start_leg_siprec(
        self,
        id: str,
        *,
        srs_uri: str,
        leg_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        auth_username: typing.Optional[str] = OMIT,
        auth_password: typing.Optional[str] = OMIT,
        headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leg:
        """
        Originates a SIPREC recording session (RFC 7866) carrying one call as two `sendonly` sections: what the far end says, and what this server sends them. No room is involved. `leg_ids` is ignored here — the two sections are fixed. Returns the resulting `siprec_out` leg; delete it to end the session. Requires `SIPREC_SRC_ENABLED=true`.

        Parameters
        ----------
        id : str
            Leg ID

        srs_uri : str
            SIP URI of the session recording server, e.g. "sip:srs@recorder.example.com:5060;transport=tcp". A recording session carries the metadata document alongside the SDP and exceeds the UDP message limit, so the target should accept TCP. The transport comes from the URI: ";transport=tcp", or "sips:" / ";transport=tls" for TLS.

        leg_ids : typing.Optional[typing.Sequence[str]]
            Which participants to record. Each entry is either a leg ID (that leg's own audio) or "<legID>#<streamID>" for one of a leg's secondary audio streams mixed into the room. Empty or absent records every participant. An entry that is not in the room is a 404.

        session_id : typing.Optional[str]
            Communication session identifier put in the recording metadata. Defaults to the room ID.

        app_id : typing.Optional[str]
            Application identifier tagged onto the resulting leg and its events.

        auth_username : typing.Optional[str]
            SIP digest username, when the recording server challenges the INVITE.

        auth_password : typing.Optional[str]
            SIP digest password, when the recording server challenges the INVITE.

        headers : typing.Optional[typing.Dict[str, str]]
            Extra SIP headers to include in the INVITE. Require: siprec is always sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Recording session established

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.start_leg_siprec(
            id="id",
            srs_uri="srs_uri",
        )
        """
        _response = self._raw_client.start_leg_siprec(
            id,
            srs_uri=srs_uri,
            leg_ids=leg_ids,
            session_id=session_id,
            app_id=app_id,
            auth_username=auth_username,
            auth_password=auth_password,
            headers=headers,
            request_options=request_options,
        )
        return _response.data

    def list_leg_streams(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LegStreamView]:
        """
        Returns every negotiated m=audio section on the leg, in m-line order. A single-stream call has exactly one entry, the primary.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LegStreamView]
            Audio streams in m-line order

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.list_leg_streams(
            id="id",
        )
        """
        _response = self._raw_client.list_leg_streams(id, request_options=request_options)
        return _response.data

    def add_leg_stream(
        self,
        id: str,
        *,
        direction: typing.Optional[AddLegStreamRequestDirection] = OMIT,
        lang: typing.Optional[str] = OMIT,
        content: typing.Optional[AddLegStreamRequestContent] = OMIT,
        label: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Negotiates an additional m=audio section with a re-INVITE (RFC 3264 §8.1). The new section is appended below the existing ones and binds its own RTP port. Use it to carry a second independent audio stream — a translated feed, for example — alongside the original. Set `content` to "alt" and `lang` to the feed's language so the peer can tell them apart. A peer that answers the new section with port 0 leaves the call untouched and this returns 409.

        Parameters
        ----------
        id : str
            Leg ID

        direction : typing.Optional[AddLegStreamRequestDirection]
            Media direction for the new stream, from this server's point of view. Defaults to sendrecv.

        lang : typing.Optional[str]
            BCP 47 language tag advertised as a=lang (RFC 8866), e.g. "es-ES" for a Spanish translation feed.

        content : typing.Optional[AddLegStreamRequestContent]
            Value advertised as a=content (RFC 4796). Use "main" for original audio and "alt" for an alternative feed such as a translation.

        label : typing.Optional[str]
            Value advertised as a=label (RFC 4574), for correlating the stream with external metadata.

        room_id : typing.Optional[str]
            If set, attach the new stream to this room once it is negotiated.

        role : typing.Optional[str]
            Routing role to apply when room_id is set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Stream negotiated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.add_leg_stream(
            id="id",
        )
        """
        _response = self._raw_client.add_leg_stream(
            id,
            direction=direction,
            lang=lang,
            content=content,
            label=label,
            room_id=room_id,
            role=role,
            request_options=request_options,
        )
        return _response.data

    def get_leg_stream(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegStreamView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Audio stream

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.get_leg_stream(
            id="id",
            stream_id="streamId",
        )
        """
        _response = self._raw_client.get_leg_stream(id, stream_id, request_options=request_options)
        return _response.data

    def remove_leg_stream(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Disables the stream with a re-INVITE carrying port 0 for its section (RFC 3264 §8.2) and releases its RTP port. The m-line slot survives as a tombstone — the m-line count never decreases for the life of a dialog — so a later added stream takes a new position. The primary stream carries the call and cannot be removed.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.remove_leg_stream(
            id="id",
            stream_id="streamId",
        )
        """
        _response = self._raw_client.remove_leg_stream(id, stream_id, request_options=request_options)
        return _response.data

    def update_leg_stream(
        self,
        id: str,
        stream_id: str,
        *,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Updates the stream's role in place and, when the stream is mixed into a room, recomputes that room's matrix-derived allow-sets atomically (single mixer-mutex acquisition), so no audio bleeds through mid-change. Emits `leg.stream_role_changed` and `room.routing_changed` with `reason: leg_stream_role_changed`.

        Only the role is mutable here. The SDP-level attributes — direction, lang, content, label — are fixed when the stream is negotiated; change them by removing the stream and adding a new one.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        role : typing.Optional[str]
            New routing role for this stream inside its room. The room's routing matrix decides who hears it. Pass an empty string to clear the role (full mesh). Omit to leave it untouched. Applied atomically — the room's allow-sets are recomputed in a single mixer-mutex acquisition, so no audio bleeds through mid-change.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.update_leg_stream(
            id="id",
            stream_id="streamId",
        )
        """
        _response = self._raw_client.update_leg_stream(id, stream_id, role=role, request_options=request_options)
        return _response.data

    def attach_leg_stream_room(
        self,
        id: str,
        stream_id: str,
        *,
        room_id: str,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Attaches one of the leg's secondary streams to a room, which may differ from the leg's own room — that is what lets an original audio stream and a translated one be mixed separately. A leg never hears its own other streams, whatever the routing matrix says.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        room_id : str
            Room to mix this stream into. May differ from the leg's own room.

        role : typing.Optional[str]
            Routing role for the stream inside that room. The room's routing matrix decides who hears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.attach_leg_stream_room(
            id="id",
            stream_id="streamId",
            room_id="room_id",
        )
        """
        _response = self._raw_client.attach_leg_stream_room(
            id, stream_id, room_id=room_id, role=role, request_options=request_options
        )
        return _response.data

    def detach_leg_stream_room(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegStreamView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.detach_leg_stream_room(
            id="id",
            stream_id="streamId",
        )
        """
        _response = self._raw_client.detach_leg_stream_room(id, stream_id, request_options=request_options)
        return _response.data

    def set_leg_role(self, id: str, *, role: str, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Updates the leg's routing role and, if the leg is currently in a room, recomputes the room's matrix-derived allow-sets atomically (single mixer-mutex acquisition). The next mix tick (≤ 20 ms) reflects the change.

        Parameters
        ----------
        id : str
            Leg ID

        role : str
            New routing role for the leg. The room's routing matrix decides which other legs this leg hears and is heard by based on roles. Pass an empty string to clear the role (full mesh).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.set_leg_role(
            id="id",
            role="role",
        )
        """
        _response = self._raw_client.set_leg_role(id, role=role, request_options=request_options)
        return _response.data

    def set_leg_custom_data(
        self, id: str, *, custom_data: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> Leg:
        """
        Replaces the leg's `custom_data` outright — there is no merge. The new value is carried at the top level of every event published for this leg from the next event onwards, and is released after `leg.disconnected`. Sending `null` clears it, the same as DELETE.

        Parameters
        ----------
        id : str
            Leg ID

        custom_data : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.set_leg_custom_data(
            id="id",
            custom_data={"key": "value"},
        )
        """
        _response = self._raw_client.set_leg_custom_data(id, custom_data=custom_data, request_options=request_options)
        return _response.data

    def delete_leg_custom_data(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Removes the leg's `custom_data`. Subsequent events for this leg omit the field. Idempotent: clearing a leg that has none succeeds.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.legs.delete_leg_custom_data(
            id="id",
        )
        """
        _response = self._raw_client.delete_leg_custom_data(id, request_options=request_options)
        return _response.data


class AsyncLegsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLegsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLegsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLegsClient
        """
        return self._raw_client

    async def list_legs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Leg]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Leg]
            Array of legs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.list_legs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_legs(request_options=request_options)
        return _response.data

    async def create_leg(
        self,
        *,
        type: CreateLegRequestType,
        to: typing.Optional[str] = OMIT,
        uri: typing.Optional[str] = OMIT,
        from_: typing.Optional[str] = OMIT,
        outbound_proxy: typing.Optional[str] = OMIT,
        privacy: typing.Optional[str] = OMIT,
        ring_timeout: typing.Optional[int] = OMIT,
        max_duration: typing.Optional[int] = OMIT,
        codecs: typing.Optional[typing.Sequence[CreateLegRequestCodecsItem]] = OMIT,
        headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        auth: typing.Optional[SipAuth] = OMIT,
        webhook_url: typing.Optional[str] = OMIT,
        webhook_secret: typing.Optional[str] = OMIT,
        amd: typing.Optional[AmdParams] = OMIT,
        accept_dtmf: typing.Optional[bool] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        speech_detection: typing.Optional[bool] = OMIT,
        rtt: typing.Optional[bool] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        streams: typing.Optional[typing.Sequence[CreateLegStream]] = OMIT,
        url: typing.Optional[str] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        wire_format: typing.Optional[CreateLegRequestWireFormat] = OMIT,
        sample_format: typing.Optional[CreateLegRequestSampleFormat] = OMIT,
        livekit: typing.Optional[LiveKitParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leg:
        """
        Originate a new outbound leg. The `type` field selects the transport: `sip` originates a SIP INVITE; `whatsapp` originates a WhatsApp call through Meta; `websocket` dials a remote WebSocket endpoint (audio is PCM in either binary or `json_base64` framing, with bidirectional text and caller-supplied X-/P- headers). For `sip` legs, `outbound_proxy` sets the next hop for this INVITE as a loose `Route` header, leaving the Request-URI unchanged. It outranks the matched trunk's `outbound_proxy` and `SIP_OUTBOUND_PROXY`; a `to` that resolves to an AOR registered to this server outranks all three and is delivered to the bound contact.

        Parameters
        ----------
        type : CreateLegRequestType
            Leg type

        to : typing.Optional[str]
            Destination. For sip legs, a SIP URI (e.g. "sip:alice@example.com"); a "sips:" URI or a ";transport=tls" param sends the INVITE over TLS, and ";transport=tcp" over TCP. For whatsapp legs, an E.164 phone number (with or without '+').

        uri : typing.Optional[str]
            Deprecated alias for `to` (sip legs only). Prefer `to`.

        from_ : typing.Optional[str]
            Caller ID. A bare user-part (e.g. "+15551234567", "alice") sets the user of the SIP From header. A full SIP URI (e.g. "sip:alice@pbx.example.com") sets both the user and the host; otherwise the host comes from the matched trunk's AOR realm, falling back to SIP_DOMAIN.

        outbound_proxy : typing.Optional[str]
            Next-hop SIP proxy for this INVITE, attached as a loose "Route" header (the Request-URI is left unchanged). Overrides the matched trunk's outbound_proxy and SIP_OUTBOUND_PROXY. Ignored when "to" resolves to an AOR registered to this server, which is delivered to the registered contact instead. SIP legs only.

        privacy : typing.Optional[str]
            SIP Privacy header value (e.g. "id", "none")

        ring_timeout : typing.Optional[int]
            Seconds to wait for answer; 0 = no timeout

        max_duration : typing.Optional[int]
            Maximum call duration in seconds after connect. Automatically hung up when reached. 0 or omitted = no limit.

        codecs : typing.Optional[typing.Sequence[CreateLegRequestCodecsItem]]
            Codec preference order (sip legs only)

        headers : typing.Optional[typing.Dict[str, str]]
            Custom headers to include in the outbound INVITE (sip/whatsapp) or the WebSocket upgrade request (websocket)

        room_id : typing.Optional[str]
            Room ID to auto-add the leg to once media is ready (early_media or connected). If the room does not exist, it is automatically created.

        auth : typing.Optional[SipAuth]
            Digest auth credentials. Required for whatsapp legs (Meta-issued password; username defaults to `from` with '+' stripped). Optional for sip legs (sipgo retries on 401/407 challenge).

        webhook_url : typing.Optional[str]
            Route all events for this leg exclusively to this URL instead of global webhooks.

        webhook_secret : typing.Optional[str]
            HMAC-SHA256 signing secret for the per-leg webhook.

        amd : typing.Optional[AmdParams]
            Enable Answering Machine Detection on outbound calls. Include the object (even empty) to enable with defaults; omit to disable.

        accept_dtmf : typing.Optional[bool]
            If false, this leg will not receive DTMF digits broadcast from other legs in the same room. Defaults to true.

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events for this leg. Use to filter the WebSocket event stream by app.

        speech_detection : typing.Optional[bool]
            If true, emit speaking.started and speaking.stopped events for this leg. If false, suppress them. Omit to use the server default (SPEECH_DETECTION_ENABLED env var, default false).

        rtt : typing.Optional[bool]
            For sip legs: offer Real-Time Text (ITU-T T.140 over RTP per RFC 4103) alongside audio. For websocket legs: enable the bidirectional text-message channel. Default: false.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited).

        streams : typing.Optional[typing.Sequence[CreateLegStream]]
            SIP outbound only. Extra m=audio sections to offer alongside the call's primary bidirectional audio, so a multi-stream call is established by the first INVITE instead of a follow-up re-INVITE. Each entry binds its own RTP port and may be mixed into its own room. To add a stream to a call that is already up, use POST /v1/legs/{id}/streams instead.

        url : typing.Optional[str]
            WebSocket target URL (ws:// or wss://) for outbound websocket legs. Required when type=websocket.

        sample_rate : typing.Optional[int]
            PCM sample rate for websocket legs. The room's mixer automatically resamples between this and the room rate.

        wire_format : typing.Optional[CreateLegRequestWireFormat]
            Audio framing for websocket legs. `binary` ships raw PCM as WebSocket binary frames; `json_base64` wraps PCM as `{"type":"audio","audio":"<base64>"}` text frames (browser-friendly).

        sample_format : typing.Optional[CreateLegRequestSampleFormat]
            On-the-wire PCM sample encoding for websocket legs. v1 only supports `s16le`.

        livekit : typing.Optional[LiveKitParams]
            LiveKit room join parameters (only used when type=livekit_room).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Leg created

        Examples
        --------
        import asyncio

        from fern.legs import CreateLegRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.create_leg(
                type=CreateLegRequestType.SIP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_leg(
            type=type,
            to=to,
            uri=uri,
            from_=from_,
            outbound_proxy=outbound_proxy,
            privacy=privacy,
            ring_timeout=ring_timeout,
            max_duration=max_duration,
            codecs=codecs,
            headers=headers,
            room_id=room_id,
            auth=auth,
            webhook_url=webhook_url,
            webhook_secret=webhook_secret,
            amd=amd,
            accept_dtmf=accept_dtmf,
            app_id=app_id,
            speech_detection=speech_detection,
            rtt=rtt,
            custom_data=custom_data,
            streams=streams,
            url=url,
            sample_rate=sample_rate,
            wire_format=wire_format,
            sample_format=sample_format,
            livekit=livekit,
            request_options=request_options,
        )
        return _response.data

    async def ws_leg(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Upgrades the HTTP request to a WebSocket and creates a `websocket_in` leg. Query parameters: `sample_rate` (8000/16000/24000/48000; default 16000); `wire_format` (`binary` default, or `json_base64`); `sample_format` (`s16le` only in v1); `room_id` to auto-add the leg to a room; `app_id` for event filtering; `rtt=true` to enable the bidirectional text channel; `webhook_url`/`webhook_secret` for per-leg event routing. X-* and P-* request headers (plus Authorization) are captured into the leg's `headers` map and surfaced on `leg.ringing` and in `LegView`. The leg goes straight to `connected` (no ringing/answer flow). Audio frames carry PCM16-LE mono at `sample_rate`; with `wire_format=binary` each WebSocket binary frame is exactly one 20ms PCM frame, with `json_base64` the same payload is wrapped as `{"type":"audio","audio":"<base64>"}`. Text and control messages always use JSON text frames: `{"type":"text","text":...}`, `{"type":"ping","event_id":N}`/`{"type":"pong","event_id":N}`, and `{"type":"hangup"}` to terminate from the peer side.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.ws_leg()


        asyncio.run(main())
        """
        _response = await self._raw_client.ws_leg(request_options=request_options)
        return _response.data

    async def moq_leg(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Actual HTTP method: `CONNECT`** (HTTP/3 extended-CONNECT for WebTransport). OpenAPI 3.1 does not define `connect` as a path-item method, so this operation is documented under `post` with an `x-actual-method: CONNECT` extension. Standard HTTP clients (e.g. `curl -X POST`) will receive `405 Method Not Allowed` — use a WebTransport-capable HTTP/3 client.

        **Experimental / PoC.** Upgrades an HTTP/3 extended-CONNECT request to a WebTransport session and creates an inbound MoQ leg. Reachable only over HTTP/3 on the MoQ listener (not on the regular HTTP/1.1 chi listener). Requires `MOQ_ENABLED=true` plus `MOQ_TLS_CERT_FILE` and `MOQ_TLS_KEY_FILE`. Speaks IETF draft-11 of moq-transport (via `mengelbart/moqtransport`); browser interop with draft-16 clients (moqtail, moq.dev) is not expected to work. Media is bidirectional within a single MoQ session per leg: the server publishes namespace `mix`/track `audio` (downlink, room mix) and subscribes to namespace `mic`/track `audio` (uplink, leg mic). Audio is Opus framed one frame per MoQ Object (LOC-style) at 48 kHz mono, 20 ms frames. Query parameters: `sample_rate` (only `48000` is accepted — the encoder/decoder are hard-wired to 48 kHz; default 48000); `room_id` to auto-add the leg to a room; `app_id` for event filtering; `webhook_url`/`webhook_secret` for per-leg event routing. X-* and P-* request headers (plus Authorization) are captured into the leg's `headers` map and surfaced on `LegView`. The leg goes straight to `connected` (no ringing/answer flow); no DTMF, no RTT, and event parity is limited to `leg.connected` / `leg.disconnected`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.moq_leg()


        asyncio.run(main())
        """
        _response = await self._raw_client.moq_leg(request_options=request_options)
        return _response.data

    async def get_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Leg details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.get_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leg(id, request_options=request_options)
        return _response.data

    async def delete_leg(
        self,
        id: str,
        *,
        reason: typing.Optional[DeleteLegRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Validates the leg exists and queues a hangup. The HTTP call returns 202 as soon as the leg is found; the SIP work and cleanup run in the background, and the eventual disconnection is observed via the `leg.disconnected` event.

        Without a request body the legacy behavior is preserved: SIP BYE on connected legs (`cdr.reason: "api_hangup"`), or dialog cancel on unanswered inbound legs (`cdr.reason: "caller_cancel"`).

        With `{"reason": "<value>"}` and an unanswered SIP inbound leg (state `ringing` or `early_media`), VoiceBlender sends a final non-2xx response instead of BYE/cancel: `busy`→486, `declined`/`rejected`→603, `unavailable`→480, `not_found`→404, `forbidden`→403, `server_error`→500. The reason value is passed through to `leg.disconnected`'s `cdr.reason`.

        For connected legs the request body is ignored.

        Parameters
        ----------
        id : str
            Leg ID

        reason : typing.Optional[DeleteLegRequestReason]
            Disconnect reason. Only honored for unanswered SIP inbound legs (state `ringing` or `early_media`); on connected legs the body is ignored and the leg is hung up with the legacy `api_hangup` reason. The value flows through to `leg.disconnected`'s `cdr.reason` and selects the SIP final response: `busy`→486, `declined`/`rejected`→603, `unavailable`→480, `not_found`→404, `forbidden`→403, `server_error`→500.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.delete_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_leg(id, reason=reason, request_options=request_options)
        return _response.data

    async def answer_leg(
        self,
        id: str,
        *,
        speech_detection: typing.Optional[bool] = OMIT,
        codec: typing.Optional[AnswerLegRequestCodec] = OMIT,
        streams: typing.Optional[typing.Sequence[AnswerLegStream]] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Signals the inbound-call goroutine to send 200 OK. The HTTP call returns 202 immediately; the actual SIP 200 OK is sent in the background, and the leg's transition is observed via `leg.connected`. Pre-condition failures (wrong state, unknown codec) still return 4xx synchronously. When the caller offers several m=audio sections they are all accepted; `streams` optionally routes each accepted stream beyond the primary into its own room, applied once the answer is negotiated.

        Parameters
        ----------
        id : str
            Leg ID

        speech_detection : typing.Optional[bool]
            If true, emit speaking.started and speaking.stopped events for this leg. If false, suppress them. Omit to use the server default (SPEECH_DETECTION_ENABLED env var, default false).

        codec : typing.Optional[AnswerLegRequestCodec]
            Explicit codec for the answer SDP. Must appear in the remote offer's offered_codecs list. Omit to use the server's default preference order.

        streams : typing.Optional[typing.Sequence[AnswerLegStream]]
            Rooms for the caller's additional audio streams, applied once the answer is negotiated. Positional: entry i addresses the i-th accepted stream beyond the primary, in m-line order — the caller's offer decides how many exist, so an entry with no matching stream is ignored. Use POST /v1/legs/{id}/streams/{streamId}/room to re-route a stream later.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.answer_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.answer_leg(
            id,
            speech_detection=speech_detection,
            codec=codec,
            streams=streams,
            custom_data=custom_data,
            request_options=request_options,
        )
        return _response.data

    async def ring_leg(
        self,
        id: str,
        *,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Queues a SIP 180 Ringing provisional response with no SDP. Use when `SIP_AUTO_RINGING=false` (the default) and you want to indicate alerting before deciding to early-media or answer. Idempotent: each call emits another 180 — receivers tolerate re-sends. The HTTP call returns 202 as soon as the request is validated; SIP-level send failures surface as `leg.command_failed` with `command="ring"`.

        Parameters
        ----------
        id : str
            Leg ID

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.ring_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ring_leg(id, custom_data=custom_data, request_options=request_options)
        return _response.data

    async def challenge_leg(
        self,
        id: str,
        *,
        realm: str,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        ha1: typing.Optional[str] = OMIT,
        algorithm: typing.Optional[str] = OMIT,
        qop: typing.Optional[typing.Sequence[str]] = OMIT,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends a SIP 401 Unauthorized carrying a `WWW-Authenticate` digest challenge on an unanswered inbound INVITE. The current leg is torn down (a `leg.disconnected` with `reason="challenged"` is published); the UAC's credentialed re-INVITE arrives as a new inbound call surfaced via `leg.ringing` with `authenticated=true` once VoiceBlender verifies the response against the supplied credential. Provide either `password` or `ha1`. An invalid retry is answered with 403 Forbidden and never surfaced.

        Parameters
        ----------
        id : str
            Leg ID

        realm : str

        username : typing.Optional[str]

        password : typing.Optional[str]

        ha1 : typing.Optional[str]

        algorithm : typing.Optional[str]

        qop : typing.Optional[typing.Sequence[str]]

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.challenge_leg(
                id="id",
                realm="realm",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.challenge_leg(
            id,
            realm=realm,
            username=username,
            password=password,
            ha1=ha1,
            algorithm=algorithm,
            qop=qop,
            max_expires=max_expires,
            request_options=request_options,
        )
        return _response.data

    async def early_media_leg(
        self,
        id: str,
        *,
        codec: typing.Optional[EarlyMediaLegRequestCodec] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Queues a SIP 183 Session Progress with SDP and the RTP/codec setup. The HTTP call returns 202 as soon as the request is validated; the leg transitions to `early_media` state asynchronously, observable via `leg.early_media`. Setup failures surface as `leg.command_failed` with `command="early_media"`.

        Parameters
        ----------
        id : str
            Leg ID

        codec : typing.Optional[EarlyMediaLegRequestCodec]
            Explicit codec for the 183 Session Progress SDP. Must appear in the remote offer's offered_codecs list. Omit to use the server's default preference order.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited). Omit to leave any existing value untouched; send null to clear it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.early_media_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.early_media_leg(
            id, codec=codec, custom_data=custom_data, request_options=request_options
        )
        return _response.data

    async def mute_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        A muted leg's audio is excluded from the room mix and speaking events are suppressed. Taps (recording/STT) still receive the muted leg's own audio.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg muted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.mute_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mute_leg(id, request_options=request_options)
        return _response.data

    async def unmute_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg unmuted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.unmute_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unmute_leg(id, request_options=request_options)
        return _response.data

    async def deaf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        A deaf leg stops receiving the room mix. Its own audio is still contributed to the mix and still reaches taps (recording/STT) unless it is also muted.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg deafened

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.deaf_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deaf_leg(id, request_options=request_options)
        return _response.data

    async def undeaf_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg undeafened

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.undeaf_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undeaf_leg(id, request_options=request_options)
        return _response.data

    async def hold_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queues a re-INVITE with `sendonly` SDP direction. The HTTP call returns 202 as soon as the leg is validated; the re-INVITE is sent in the background and success surfaces as `leg.hold`. Failures surface as `leg.command_failed` with `command="hold"`. The RTP timeout is paused while held, and a 2-hour auto-hangup timer starts.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.hold_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.hold_leg(id, request_options=request_options)
        return _response.data

    async def unhold_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Queues a re-INVITE with `sendrecv` SDP direction. The HTTP call returns 202; success surfaces as `leg.unhold`, failures as `leg.command_failed` with `command="unhold"`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.unhold_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unhold_leg(id, request_options=request_options)
        return _response.data

    async def transfer_leg(
        self,
        id: str,
        *,
        target: str,
        replaces_leg_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Asynchronously transfers a SIP leg. The HTTP call returns 202 as soon as the request is validated; the REFER is sent in the background and its outcome is surfaced through `leg.transfer_initiated` / `leg.transfer_progress` / `leg.transfer_completed` / `leg.transfer_failed` events. Blind transfer when `replaces_leg_id` is omitted; attended transfer when present (the named leg's dialog identity is embedded as a Replaces parameter per RFC 3891). On terminal 2xx the leg (and the replaces leg, if any) is hung up automatically.

        Parameters
        ----------
        id : str
            Leg ID

        target : str
            SIP URI to transfer the call to (e.g. "sip:bob@example.com").

        replaces_leg_id : typing.Optional[str]
            ID of an existing connected SIP leg whose dialog should be replaced (attended transfer). Omit for blind transfer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.transfer_leg(
                id="id",
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_leg(
            id, target=target, replaces_leg_id=replaces_leg_id, request_options=request_options
        )
        return _response.data

    async def accept_transfer(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Accepts an inbound transfer surfaced via `leg.transfer_requested` (default app-driven model, `SIP_REFER_AUTO_DIAL=false`). Sends `202 Accepted` to the referrer and a `NOTIFY` sipfrag `100 Trying`, keeping the refer subscription open. `{id}` is the referrer leg (the leg that received the REFER). After accepting, re-bridge as needed and report progress via `.../transfer/progress` and the outcome via `.../transfer/complete`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.accept_transfer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_transfer(id, request_options=request_options)
        return _response.data

    async def transfer_progress(
        self,
        id: str,
        *,
        status_code: int,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends an interim sipfrag `NOTIFY` (e.g. `180 Ringing`) on an accepted inbound transfer so the referrer's UA reflects real progress. The subscription stays active.

        Parameters
        ----------
        id : str
            Leg ID

        status_code : int

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.transfer_progress(
                id="id",
                status_code=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_progress(
            id, status_code=status_code, reason=reason, request_options=request_options
        )
        return _response.data

    async def complete_transfer(
        self,
        id: str,
        *,
        success: bool,
        status_code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Terminates an accepted inbound transfer with a final sipfrag `NOTIFY` and emits `leg.transfer_completed` (on success) or `leg.transfer_failed`. `success:true` sends `200 OK`; otherwise `status_code`/`reason` (default 500) carry the failure. The referrer leg is left for the app to hang up.

        Parameters
        ----------
        id : str
            Leg ID

        success : bool

        status_code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.complete_transfer(
                id="id",
                success=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_transfer(
            id, success=success, status_code=status_code, reason=reason, request_options=request_options
        )
        return _response.data

    async def decline_transfer(
        self,
        id: str,
        *,
        code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Rejects a parked (not-yet-accepted) inbound transfer, replying to the referrer with a non-2xx (`603 Decline` by default; override via `code`/`reason`) and emitting `leg.transfer_failed`.

        Parameters
        ----------
        id : str
            Leg ID

        code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.decline_transfer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decline_transfer(
            id, code=code, reason=reason, request_options=request_options
        )
        return _response.data

    async def send_dtmf(
        self, id: str, *, digits: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        digits : str
            DTMF digits to send (0-9, *, #)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Digits sent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.send_dtmf(
                id="id",
                digits="digits",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_dtmf(id, digits=digits, request_options=request_options)
        return _response.data

    async def accept_dtmf_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Allow this leg to receive DTMF digits broadcast from other legs in the same room. This is the default state for new legs.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            DTMF reception enabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.accept_dtmf_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_dtmf_leg(id, request_options=request_options)
        return _response.data

    async def reject_dtmf_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Block this leg from receiving DTMF digits broadcast from other legs in the same room. DTMF received from this leg's own far end is still emitted as a leg.dtmf event.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            DTMF reception disabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.reject_dtmf_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_dtmf_leg(id, request_options=request_options)
        return _response.data

    async def send_rtt(
        self, id: str, *, text: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends UTF-8 text on the leg's RTT (T.140 / RFC 4103) media stream. Requires that the SDP offer/answer agreed on an m=text section with the remote UA. Enable RTT on the server with RTT_ENABLED=true.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            UTF-8 text to send. May be one or more characters and may include T.140 control codes (e.g. backspace U+0008, CR/LF).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Text sent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.send_rtt(
                id="id",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_rtt(id, text=text, request_options=request_options)
        return _response.data

    async def accept_rtt_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Allow this leg to receive RTT text broadcast from other legs in the same room and to emit rtt.received events for incoming text. Default state for new legs.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            RTT reception enabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.accept_rtt_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_rtt_leg(id, request_options=request_options)
        return _response.data

    async def reject_rtt_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Block this leg from receiving RTT text broadcast from other legs in the same room and suppress rtt.received events for this leg.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            RTT reception disabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.reject_rtt_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_rtt_leg(id, request_options=request_options)
        return _response.data

    async def play_leg(
        self,
        id: str,
        *,
        url: str,
        tone: str,
        mime_type: str,
        repeat: int,
        volume: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        url : str
            URL of the audio file (mutually exclusive with tone)

        tone : str
            Built-in telephone tone name. Format: {country}_{type} or bare {type} (defaults to US). Types: ringback, busy, dial, congestion. Countries: us, gb, de, fr, au, jp, it, in, br, pl, ru. Examples: us_ringback, gb_busy, dial.

        mime_type : str
            MIME type (e.g. audio/wav). Required when using url.

        repeat : int
            Number of times to repeat playback (url only)

        volume : int
            Volume adjustment in dB (-8 to 8)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Playback started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.play_leg(
                id="id",
                url="url",
                tone="tone",
                mime_type="mime_type",
                repeat=1,
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.play_leg(
            id, url=url, tone=tone, mime_type=mime_type, repeat=repeat, volume=volume, request_options=request_options
        )
        return _response.data

    async def stop_play_leg(
        self, id: str, playback_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        playback_id : str
            Playback ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Playback stopped

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.stop_play_leg(
                id="id",
                playback_id="playbackID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_play_leg(id, playback_id, request_options=request_options)
        return _response.data

    async def volume_play_leg(
        self, id: str, playback_id: str, *, volume: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        playback_id : str
            Playback ID

        volume : int
            Volume adjustment (-8 to 8, ~3dB per step, 0 = unchanged)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Volume updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.volume_play_leg(
                id="id",
                playback_id="playbackID",
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.volume_play_leg(
            id, playback_id, volume=volume, request_options=request_options
        )
        return _response.data

    async def tts_leg(
        self,
        id: str,
        *,
        text: str,
        voice: str,
        model_id: str,
        volume: int,
        language: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        provider: typing.Optional[TtsRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Synthesizes the provided text using the configured TTS provider and plays the audio on the leg. When `TTS_CACHE_ENABLED=true`, identical requests (same text, voice, model, language, and prompt) are stored on disk in `TTS_CACHE_DIR` and persist across restarts, without calling the external provider.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            Text to synthesize

        voice : str
            Provider-specific voice identifier. ElevenLabs: voice name or ID. AWS Polly: voice ID (e.g. Joanna, Matthew). Google Cloud: voice name — either full format (e.g. en-US-Neural2-F) or short name for Gemini models (e.g. Achernar, Kore). Deepgram: model name (e.g. aura-2-asteria-en).

        model_id : str
            Provider-specific model/engine. ElevenLabs: model ID. AWS Polly: engine (standard, neural, long-form, generative; default neural). Google Cloud: model name (e.g. gemini-2.5-pro-tts, chirp3-hd).

        volume : int
            Volume adjustment in dB (-8 to 8)

        language : typing.Optional[str]
            Language code (e.g. "en-US", "pl-pl"). Required for Google Gemini TTS voices that use short names (e.g. Achernar). Auto-extracted from full voice names like en-US-Neural2-F.

        prompt : typing.Optional[str]
            Style/tone instruction for promptable voice models (Google Gemini TTS only). E.g. "Read aloud in a warm, welcoming tone."

        provider : typing.Optional[TtsRequestProvider]
            TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"

        api_key : typing.Optional[str]
            ElevenLabs: API key override (falls back to ELEVENLABS_API_KEY env var). AWS: optional ACCESS_KEY:SECRET_KEY override (falls back to default AWS credential chain). Google Cloud: optional API key override (falls back to Application Default Credentials). Deepgram: API key override (falls back to DEEPGRAM_API_KEY env var).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS playback started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.tts_leg(
                id="id",
                text="text",
                voice="voice",
                model_id="model_id",
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.tts_leg(
            id,
            text=text,
            voice=voice,
            model_id=model_id,
            volume=volume,
            language=language,
            prompt=prompt,
            provider=provider,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def preflight_tts_leg(
        self,
        id: str,
        *,
        text: str,
        voice: str,
        model_id: str,
        volume: int,
        language: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        provider: typing.Optional[TtsRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Stages a speculative reply. The audio is synthesized and buffered in memory but not played, so that committing it starts playback with no synthesis delay. Intended for the turn-taking loop of a voice agent: start a draft reply on the `eager_end_of_turn` `stt.turn` event, then commit it on `end_of_turn` or discard it on `turn_resumed`. A `tts.staged` event reports when the audio is ready; synthesis failures are reported on `tts.error`. Staged utterances are dropped after `TTS_PREFLIGHT_TTL` or when the leg ends, and at most `TTS_PREFLIGHT_MAX_PER_LEG` may be staged on one leg at a time. Preflight is leg-scoped; use `POST /rooms/{id}/tts` for room announcements.

        Parameters
        ----------
        id : str
            Leg ID

        text : str
            Text to synthesize

        voice : str
            Provider-specific voice identifier. ElevenLabs: voice name or ID. AWS Polly: voice ID (e.g. Joanna, Matthew). Google Cloud: voice name — either full format (e.g. en-US-Neural2-F) or short name for Gemini models (e.g. Achernar, Kore). Deepgram: model name (e.g. aura-2-asteria-en).

        model_id : str
            Provider-specific model/engine. ElevenLabs: model ID. AWS Polly: engine (standard, neural, long-form, generative; default neural). Google Cloud: model name (e.g. gemini-2.5-pro-tts, chirp3-hd).

        volume : int
            Volume adjustment in dB (-8 to 8)

        language : typing.Optional[str]
            Language code (e.g. "en-US", "pl-pl"). Required for Google Gemini TTS voices that use short names (e.g. Achernar). Auto-extracted from full voice names like en-US-Neural2-F.

        prompt : typing.Optional[str]
            Style/tone instruction for promptable voice models (Google Gemini TTS only). E.g. "Read aloud in a warm, welcoming tone."

        provider : typing.Optional[TtsRequestProvider]
            TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"

        api_key : typing.Optional[str]
            ElevenLabs: API key override (falls back to ELEVENLABS_API_KEY env var). AWS: optional ACCESS_KEY:SECRET_KEY override (falls back to default AWS credential chain). Google Cloud: optional API key override (falls back to Application Default Credentials). Deepgram: API key override (falls back to DEEPGRAM_API_KEY env var).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS staged

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.preflight_tts_leg(
                id="id",
                text="text",
                voice="voice",
                model_id="model_id",
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preflight_tts_leg(
            id,
            text=text,
            voice=voice,
            model_id=model_id,
            volume=volume,
            language=language,
            prompt=prompt,
            provider=provider,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def commit_tts_leg(
        self, id: str, tts_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Starts playback of an utterance staged by the preflight endpoint. Returns immediately, before synthesis has necessarily finished; failure is reported asynchronously on `tts.error`, exactly as for `POST /legs/{id}/tts`. Once committed, stop playback with `DELETE /legs/{id}/play/{playbackID}` using the same `tts_id`.

        Parameters
        ----------
        id : str
            Leg ID

        tts_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            TTS committed; playback starts as soon as the audio is ready

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.commit_tts_leg(
                id="id",
                tts_id="ttsID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.commit_tts_leg(id, tts_id, request_options=request_options)
        return _response.data

    async def discard_tts_leg(
        self, id: str, tts_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Discards an utterance staged by the preflight endpoint, aborting synthesis if it is still in flight. Already-committed utterances are stopped with `DELETE /legs/{id}/play/{playbackID}` instead.

        Parameters
        ----------
        id : str
            Leg ID

        tts_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Staged TTS discarded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.discard_tts_leg(
                id="id",
                tts_id="ttsID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.discard_tts_leg(id, tts_id, request_options=request_options)
        return _response.data

    async def record_leg(
        self,
        id: str,
        *,
        storage: RecordingRequestStorage,
        multi_channel: bool,
        s3bucket: str,
        s3region: str,
        s3endpoint: str,
        s3prefix: str,
        s3access_key: str,
        s3secret_key: str,
        gcs_bucket: str,
        gcs_object_name_prefix: str,
        filename: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        For SIP legs, recording is stereo (left=incoming, right=outgoing). For legs in a room, stereo at 16kHz (left=participant audio, right=mixed-minus-self).

        Parameters
        ----------
        id : str
            Leg ID

        storage : RecordingRequestStorage
            "file" (default) — local disk, "s3" — upload to S3 after recording stops, "gcs" — upload to Google Cloud Storage via the native GCS API (Application Default Credentials / Workload Identity)

        multi_channel : bool
            When true, record each participant to a separate mono WAV file in addition to the full mix. Only applies to room recordings.

        s3bucket : str
            S3 bucket name. Overrides S3_BUCKET env var. Required if env var is not set.

        s3region : str
            AWS region. Overrides S3_REGION env var. Default us-east-1.

        s3endpoint : str
            Custom S3 endpoint (MinIO, etc.). Overrides S3_ENDPOINT env var.

        s3prefix : str
            Key prefix (e.g. recordings/). Overrides S3_PREFIX env var.

        s3access_key : str
            AWS access key ID. Overrides default credential chain.

        s3secret_key : str
            AWS secret access key. Must be set together with s3_access_key.

        gcs_bucket : str
            GCS bucket name. Overrides GCS_BUCKET env var. Required if env var is not set when storage=gcs.

        gcs_object_name_prefix : str
            Object name prefix (e.g. recordings or recordings/). Overrides GCS_OBJECT_NAME_PREFIX env var. A trailing slash is added automatically when missing.

        filename : str
            Optional output basename for the WAV file. A .wav suffix is added when missing. Must be a single path segment (no directories). Dots inside the name are preserved (only a trailing .wav is treated as the extension). Rejected with 409 if the file already exists or another recording is using the same name. When omitted, a timestamped name is generated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RecordingRequestStorage

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.record_leg(
                id="id",
                storage=RecordingRequestStorage.FILE,
                multi_channel=True,
                s3bucket="s3_bucket",
                s3region="s3_region",
                s3endpoint="s3_endpoint",
                s3prefix="s3_prefix",
                s3access_key="s3_access_key",
                s3secret_key="s3_secret_key",
                gcs_bucket="gcs_bucket",
                gcs_object_name_prefix="gcs_object_name_prefix",
                filename="filename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record_leg(
            id,
            storage=storage,
            multi_channel=multi_channel,
            s3bucket=s3bucket,
            s3region=s3region,
            s3endpoint=s3endpoint,
            s3prefix=s3prefix,
            s3access_key=s3access_key,
            s3secret_key=s3secret_key,
            gcs_bucket=gcs_bucket,
            gcs_object_name_prefix=gcs_object_name_prefix,
            filename=filename,
            request_options=request_options,
        )
        return _response.data

    async def stop_record_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording stopped

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.stop_record_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_record_leg(id, request_options=request_options)
        return _response.data

    async def pause_record_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Replaces incoming audio with silence on the active recording until `/record/resume` is called. The WAV's timeline is preserved (silent gap where audio was paused), so reviewers can see exactly when sensitive data was excluded. Idempotent: calling while already paused returns `status: already_paused`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording paused (or already paused)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.pause_record_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_record_leg(id, request_options=request_options)
        return _response.data

    async def resume_record_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Resumes writing real audio after a prior `/record/pause`. Idempotent: calling while not paused returns `status: not_paused`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Recording resumed (or was not paused)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.resume_record_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_record_leg(id, request_options=request_options)
        return _response.data

    async def stt_leg(
        self,
        id: str,
        *,
        language: str,
        partial: bool,
        provider: typing.Optional[SttRequestProvider] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        keyterms: typing.Optional[typing.Sequence[str]] = OMIT,
        endpointing: typing.Optional[int] = OMIT,
        utterance_end_ms: typing.Optional[int] = OMIT,
        eager_eot_threshold: typing.Optional[float] = OMIT,
        eot_threshold: typing.Optional[float] = OMIT,
        eot_timeout_ms: typing.Optional[int] = OMIT,
        language_hints: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        language : str
            Language code (e.g. "en", "es")

        partial : bool
            Emit partial (non-final) transcripts

        provider : typing.Optional[SttRequestProvider]
            STT provider: "elevenlabs" (default), "deepgram" (/v1/listen), "deepgram_flux" (/v2/listen, conversational turn detection), "azure" or "speechmatics"

        api_key : typing.Optional[str]
            API key override (falls back to ELEVENLABS_API_KEY, DEEPGRAM_API_KEY, AZURE_SPEECH_KEY or SPEECHMATICS_API_KEY env var depending on provider)

        model : typing.Optional[str]
            Provider-specific model. Deepgram: default "nova-3". Deepgram Flux: "flux-general-en" (default) or "flux-general-multi". Speechmatics: "standard" (default) or "enhanced".

        keyterms : typing.Optional[typing.Sequence[str]]
            Terms to boost recognition of (Deepgram, Deepgram Flux, and Speechmatics — where they become additional_vocab).

        endpointing : typing.Optional[int]
            Deepgram: milliseconds of silence before a segment is finalized; 0 disables endpointing. Speechmatics: maps to max_delay, clamped to 700-4000 ms; 0 leaves the provider default.

        utterance_end_ms : typing.Optional[int]
            Deepgram: milliseconds of silence after which an stt.turn event with event=utterance_end is emitted. Deepgram requires interim results for this, which are requested automatically and still suppressed unless partial is true. Speechmatics: milliseconds of silence that close a turn and emit an stt.turn event with event=end_of_turn — default 600, capped at 2000, and 0 disables turn detection.

        eager_eot_threshold : typing.Optional[float]
            Deepgram Flux only: end-of-turn confidence that fires an eager_end_of_turn stt.turn event, enabling speculative generation. Must be between 0.3 and 0.9. When unset, no eager_end_of_turn or turn_resumed events are emitted at all.

        eot_threshold : typing.Optional[float]
            Deepgram Flux only: end-of-turn confidence required to close a turn. Deepgram default 0.7.

        eot_timeout_ms : typing.Optional[int]
            Deepgram Flux only: milliseconds of silence after which a turn is closed regardless of confidence. Deepgram default 5000.

        language_hints : typing.Optional[typing.Sequence[str]]
            Deepgram Flux only: candidate language codes for the "flux-general-multi" model.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            STT started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.stt_leg(
                id="id",
                language="language",
                partial=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stt_leg(
            id,
            language=language,
            partial=partial,
            provider=provider,
            api_key=api_key,
            model=model,
            keyterms=keyterms,
            endpointing=endpointing,
            utterance_end_ms=utterance_end_ms,
            eager_eot_threshold=eager_eot_threshold,
            eot_threshold=eot_threshold,
            eot_timeout_ms=eot_timeout_ms,
            language_hints=language_hints,
            request_options=request_options,
        )
        return _response.data

    async def stop_stt_leg(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            STT stopped

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.stop_stt_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_stt_leg(id, request_options=request_options)
        return _response.data

    async def finalize_stt_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Forces the provider to emit a final transcript for the audio buffered so far while the session keeps running, so a caller that knows the speaker has finished does not have to wait for the provider's own endpointing. Only the `deepgram` and `speechmatics` providers support this; `deepgram_flux`, `azure` and `elevenlabs` answer 501 — /v2/listen has no flush message, and Flux reports turn ends itself on stt.turn. On `speechmatics` the flush also emits an stt.turn end_of_turn event, because it is a forced end of utterance. The flushed transcript arrives on the usual stt.text event with is_final true — a segment containing no speech produces no event at all, so do not block on one.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Final transcript requested

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.finalize_stt_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finalize_stt_leg(id, request_options=request_options)
        return _response.data

    async def agent_leg_eleven_labs(
        self,
        id: str,
        *,
        agent_id: str,
        first_message: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        dynamic_variables: typing.Optional[typing.Dict[str, str]] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with an ElevenLabs conversational AI agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        agent_id : str
            ElevenLabs agent ID

        first_message : typing.Optional[str]
            Override the agent's first message

        language : typing.Optional[str]
            Language code (e.g. "en", "es")

        dynamic_variables : typing.Optional[typing.Dict[str, str]]
            Key-value pairs passed to the agent as dynamic variables

        api_key : typing.Optional[str]
            API key override (falls back to ELEVENLABS_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.agent_leg_eleven_labs(
                id="id",
                agent_id="agent_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_leg_eleven_labs(
            id,
            agent_id=agent_id,
            first_message=first_message,
            language=language,
            dynamic_variables=dynamic_variables,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_leg_vapi(
        self,
        id: str,
        *,
        assistant_id: str,
        first_message: typing.Optional[str] = OMIT,
        variable_values: typing.Optional[typing.Dict[str, str]] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a VAPI conversational AI agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        assistant_id : str
            VAPI assistant ID

        first_message : typing.Optional[str]
            Override the agent's first message

        variable_values : typing.Optional[typing.Dict[str, str]]
            Key-value pairs passed as VAPI variable values (assistantOverrides.variableValues)

        api_key : typing.Optional[str]
            API key override (falls back to VAPI_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.agent_leg_vapi(
                id="id",
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_leg_vapi(
            id,
            assistant_id=assistant_id,
            first_message=first_message,
            variable_values=variable_values,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_leg_pipecat(
        self, id: str, *, websocket_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a self-hosted Pipecat bot via WebSocket. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        websocket_url : str
            WebSocket URL of the Pipecat bot (e.g. ws://my-bot:8765)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.agent_leg_pipecat(
                id="id",
                websocket_url="websocket_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_leg_pipecat(
            id, websocket_url=websocket_url, request_options=request_options
        )
        return _response.data

    async def agent_leg_deepgram(
        self,
        id: str,
        *,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        greeting: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Bridges audio bidirectionally with a Deepgram Voice Agent. Standalone legs use direct audio; legs in a room use mixer taps.

        Parameters
        ----------
        id : str
            Leg ID

        settings : typing.Optional[typing.Dict[str, typing.Any]]
            Full Deepgram agent settings object (agent.listen, agent.think, agent.speak, etc.). When omitted, sensible defaults are used (nova-3 STT, gpt-4o-mini LLM, aura-2-asteria-en TTS).

        greeting : typing.Optional[str]
            Agent greeting message

        language : typing.Optional[str]
            Language code (e.g. "en", "es")

        api_key : typing.Optional[str]
            API key override (falls back to DEEPGRAM_API_KEY env var)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.agent_leg_deepgram(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_leg_deepgram(
            id,
            settings=settings,
            greeting=greeting,
            language=language,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_leg_message(
        self, id: str, *, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends a context message or instruction to the running agent. Supported by Deepgram (InjectAgentMessage), Pipecat (TextFrame), and VAPI (control URL). Returns 501 for ElevenLabs.

        Parameters
        ----------
        id : str
            Leg ID

        message : str
            Context or instruction to inject into the running agent session

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Message sent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.agent_leg_message(
                id="id",
                message="message",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_leg_message(id, message=message, request_options=request_options)
        return _response.data

    async def stop_agent_leg(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Agent stopped

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.stop_agent_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_agent_leg(id, request_options=request_options)
        return _response.data

    async def start_amd_leg(
        self,
        id: str,
        *,
        initial_silence_timeout: typing.Optional[int] = OMIT,
        greeting_duration: typing.Optional[int] = OMIT,
        after_greeting_silence: typing.Optional[int] = OMIT,
        total_analysis_time: typing.Optional[int] = OMIT,
        minimum_word_length: typing.Optional[int] = OMIT,
        beep_timeout: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        initial_silence_timeout : typing.Optional[int]
            Max milliseconds of silence before declaring no_speech

        greeting_duration : typing.Optional[int]
            Speech duration threshold (ms) above which answerer is classified as machine

        after_greeting_silence : typing.Optional[int]
            Silence duration (ms) after initial speech to declare human

        total_analysis_time : typing.Optional[int]
            Max analysis window in milliseconds. A threshold longer than this window suppresses that verdict; a window shorter than all of initial_silence_timeout, greeting_duration and after_greeting_silence is rejected, since the call could only end not_sure.

        minimum_word_length : typing.Optional[int]
            Minimum speech burst duration (ms) to count as a word

        beep_timeout : typing.Optional[int]
            Max time (ms) to wait for the voicemail beep after machine detection. 0 or omitted = disabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            AMD started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.start_amd_leg(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_amd_leg(
            id,
            initial_silence_timeout=initial_silence_timeout,
            greeting_duration=greeting_duration,
            after_greeting_silence=after_greeting_silence,
            total_analysis_time=total_analysis_time,
            minimum_word_length=minimum_word_length,
            beep_timeout=beep_timeout,
            request_options=request_options,
        )
        return _response.data

    async def get_siprec_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SiprecSessionView:
        """
        Returns the RFC 7865 recording metadata of an inbound SIPREC session (leg type `siprec_in`): every recorded participant, every negotiated media stream, and the binding between them. A stream's `a=label` is what ties the m= section to a participant, so the `streams` entries carry both the leg stream ID and the participant identity. The raw metadata document is returned verbatim in `metadata`.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiprecSessionView
            Recording session state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.get_siprec_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_siprec_session(id, request_options=request_options)
        return _response.data

    async def start_leg_siprec(
        self,
        id: str,
        *,
        srs_uri: str,
        leg_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        auth_username: typing.Optional[str] = OMIT,
        auth_password: typing.Optional[str] = OMIT,
        headers: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leg:
        """
        Originates a SIPREC recording session (RFC 7866) carrying one call as two `sendonly` sections: what the far end says, and what this server sends them. No room is involved. `leg_ids` is ignored here — the two sections are fixed. Returns the resulting `siprec_out` leg; delete it to end the session. Requires `SIPREC_SRC_ENABLED=true`.

        Parameters
        ----------
        id : str
            Leg ID

        srs_uri : str
            SIP URI of the session recording server, e.g. "sip:srs@recorder.example.com:5060;transport=tcp". A recording session carries the metadata document alongside the SDP and exceeds the UDP message limit, so the target should accept TCP. The transport comes from the URI: ";transport=tcp", or "sips:" / ";transport=tls" for TLS.

        leg_ids : typing.Optional[typing.Sequence[str]]
            Which participants to record. Each entry is either a leg ID (that leg's own audio) or "<legID>#<streamID>" for one of a leg's secondary audio streams mixed into the room. Empty or absent records every participant. An entry that is not in the room is a 404.

        session_id : typing.Optional[str]
            Communication session identifier put in the recording metadata. Defaults to the room ID.

        app_id : typing.Optional[str]
            Application identifier tagged onto the resulting leg and its events.

        auth_username : typing.Optional[str]
            SIP digest username, when the recording server challenges the INVITE.

        auth_password : typing.Optional[str]
            SIP digest password, when the recording server challenges the INVITE.

        headers : typing.Optional[typing.Dict[str, str]]
            Extra SIP headers to include in the INVITE. Require: siprec is always sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Recording session established

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.start_leg_siprec(
                id="id",
                srs_uri="srs_uri",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_leg_siprec(
            id,
            srs_uri=srs_uri,
            leg_ids=leg_ids,
            session_id=session_id,
            app_id=app_id,
            auth_username=auth_username,
            auth_password=auth_password,
            headers=headers,
            request_options=request_options,
        )
        return _response.data

    async def list_leg_streams(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LegStreamView]:
        """
        Returns every negotiated m=audio section on the leg, in m-line order. A single-stream call has exactly one entry, the primary.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LegStreamView]
            Audio streams in m-line order

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.list_leg_streams(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_leg_streams(id, request_options=request_options)
        return _response.data

    async def add_leg_stream(
        self,
        id: str,
        *,
        direction: typing.Optional[AddLegStreamRequestDirection] = OMIT,
        lang: typing.Optional[str] = OMIT,
        content: typing.Optional[AddLegStreamRequestContent] = OMIT,
        label: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Negotiates an additional m=audio section with a re-INVITE (RFC 3264 §8.1). The new section is appended below the existing ones and binds its own RTP port. Use it to carry a second independent audio stream — a translated feed, for example — alongside the original. Set `content` to "alt" and `lang` to the feed's language so the peer can tell them apart. A peer that answers the new section with port 0 leaves the call untouched and this returns 409.

        Parameters
        ----------
        id : str
            Leg ID

        direction : typing.Optional[AddLegStreamRequestDirection]
            Media direction for the new stream, from this server's point of view. Defaults to sendrecv.

        lang : typing.Optional[str]
            BCP 47 language tag advertised as a=lang (RFC 8866), e.g. "es-ES" for a Spanish translation feed.

        content : typing.Optional[AddLegStreamRequestContent]
            Value advertised as a=content (RFC 4796). Use "main" for original audio and "alt" for an alternative feed such as a translation.

        label : typing.Optional[str]
            Value advertised as a=label (RFC 4574), for correlating the stream with external metadata.

        room_id : typing.Optional[str]
            If set, attach the new stream to this room once it is negotiated.

        role : typing.Optional[str]
            Routing role to apply when room_id is set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Stream negotiated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.add_leg_stream(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_leg_stream(
            id,
            direction=direction,
            lang=lang,
            content=content,
            label=label,
            room_id=room_id,
            role=role,
            request_options=request_options,
        )
        return _response.data

    async def get_leg_stream(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegStreamView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Audio stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.get_leg_stream(
                id="id",
                stream_id="streamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leg_stream(id, stream_id, request_options=request_options)
        return _response.data

    async def remove_leg_stream(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Disables the stream with a re-INVITE carrying port 0 for its section (RFC 3264 §8.2) and releases its RTP port. The m-line slot survives as a tombstone — the m-line count never decreases for the life of a dialog — so a later added stream takes a new position. The primary stream carries the call and cannot be removed.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.remove_leg_stream(
                id="id",
                stream_id="streamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_leg_stream(id, stream_id, request_options=request_options)
        return _response.data

    async def update_leg_stream(
        self,
        id: str,
        stream_id: str,
        *,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Updates the stream's role in place and, when the stream is mixed into a room, recomputes that room's matrix-derived allow-sets atomically (single mixer-mutex acquisition), so no audio bleeds through mid-change. Emits `leg.stream_role_changed` and `room.routing_changed` with `reason: leg_stream_role_changed`.

        Only the role is mutable here. The SDP-level attributes — direction, lang, content, label — are fixed when the stream is negotiated; change them by removing the stream and adding a new one.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        role : typing.Optional[str]
            New routing role for this stream inside its room. The room's routing matrix decides who hears it. Pass an empty string to clear the role (full mesh). Omit to leave it untouched. Applied atomically — the room's allow-sets are recomputed in a single mixer-mutex acquisition, so no audio bleeds through mid-change.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.update_leg_stream(
                id="id",
                stream_id="streamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_leg_stream(id, stream_id, role=role, request_options=request_options)
        return _response.data

    async def attach_leg_stream_room(
        self,
        id: str,
        stream_id: str,
        *,
        room_id: str,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LegStreamView:
        """
        Attaches one of the leg's secondary streams to a room, which may differ from the leg's own room — that is what lets an original audio stream and a translated one be mixed separately. A leg never hears its own other streams, whatever the routing matrix says.

        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        room_id : str
            Room to mix this stream into. May differ from the leg's own room.

        role : typing.Optional[str]
            Routing role for the stream inside that room. The room's routing matrix decides who hears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.attach_leg_stream_room(
                id="id",
                stream_id="streamId",
                room_id="room_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.attach_leg_stream_room(
            id, stream_id, room_id=room_id, role=role, request_options=request_options
        )
        return _response.data

    async def detach_leg_stream_room(
        self, id: str, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegStreamView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegStreamView
            Updated stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.detach_leg_stream_room(
                id="id",
                stream_id="streamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.detach_leg_stream_room(id, stream_id, request_options=request_options)
        return _response.data

    async def set_leg_role(self, id: str, *, role: str, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Updates the leg's routing role and, if the leg is currently in a room, recomputes the room's matrix-derived allow-sets atomically (single mixer-mutex acquisition). The next mix tick (≤ 20 ms) reflects the change.

        Parameters
        ----------
        id : str
            Leg ID

        role : str
            New routing role for the leg. The room's routing matrix decides which other legs this leg hears and is heard by based on roles. Pass an empty string to clear the role (full mesh).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.set_leg_role(
                id="id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_leg_role(id, role=role, request_options=request_options)
        return _response.data

    async def set_leg_custom_data(
        self, id: str, *, custom_data: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> Leg:
        """
        Replaces the leg's `custom_data` outright — there is no merge. The new value is carried at the top level of every event published for this leg from the next event onwards, and is released after `leg.disconnected`. Sending `null` clears it, the same as DELETE.

        Parameters
        ----------
        id : str
            Leg ID

        custom_data : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.set_leg_custom_data(
                id="id",
                custom_data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_leg_custom_data(
            id, custom_data=custom_data, request_options=request_options
        )
        return _response.data

    async def delete_leg_custom_data(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leg:
        """
        Removes the leg's `custom_data`. Subsequent events for this leg omit the field. Idempotent: clearing a leg that has none succeeds.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leg
            Updated leg view

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.legs.delete_leg_custom_data(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_leg_custom_data(id, request_options=request_options)
        return _response.data
