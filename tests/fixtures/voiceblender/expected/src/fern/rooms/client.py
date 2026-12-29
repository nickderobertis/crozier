

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_room_stream import AddRoomStream
from ..types.bridge_view import BridgeView
from ..types.leg import Leg
from ..types.recording_request_storage import RecordingRequestStorage
from ..types.room import Room
from ..types.room_routing_view import RoomRoutingView
from ..types.routing_row_update import RoutingRowUpdate
from ..types.status_response import StatusResponse
from ..types.stt_request_provider import SttRequestProvider
from ..types.tts_request_provider import TtsRequestProvider
from .raw_client import AsyncRawRoomsClient, RawRoomsClient
from .types.create_room_bridge_request_direction import CreateRoomBridgeRequestDirection
from .types.update_room_bridge_request_direction import UpdateRoomBridgeRequestDirection


OMIT = typing.cast(typing.Any, ...)


class RoomsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoomsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoomsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoomsClient
        """
        return self._raw_client

    def list_rooms(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Room]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Room]
            Array of rooms

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.list_rooms()
        """
        _response = self._raw_client.list_rooms(request_options=request_options)
        return _response.data

    def create_room(
        self,
        *,
        id: str,
        webhook_url: typing.Optional[str] = OMIT,
        webhook_secret: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Room:
        """
        Parameters
        ----------
        id : str
            Custom room ID (auto-generated UUID if omitted)

        webhook_url : typing.Optional[str]
            Route all events for this room exclusively to this URL instead of global webhooks.

        webhook_secret : typing.Optional[str]
            HMAC-SHA256 signing secret for the per-room webhook.

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events for this room. Use to filter the WebSocket event stream by app.

        sample_rate : typing.Optional[int]
            Mixer sample rate in Hz. Allowed values: 8000, 16000, 48000. Default: 16000.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Room
            Room created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.create_room(
            id="id",
        )
        """
        _response = self._raw_client.create_room(
            id=id,
            webhook_url=webhook_url,
            webhook_secret=webhook_secret,
            app_id=app_id,
            sample_rate=sample_rate,
            request_options=request_options,
        )
        return _response.data

    def get_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Room:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Room
            Room details

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.get_room(
            id="id",
        )
        """
        _response = self._raw_client.get_room(id, request_options=request_options)
        return _response.data

    def delete_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Room deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.delete_room(
            id="id",
        )
        """
        _response = self._raw_client.delete_room(id, request_options=request_options)
        return _response.data

    def add_leg_to_room(
        self,
        id: str,
        *,
        leg_id: str,
        mute: typing.Optional[bool] = OMIT,
        deaf: typing.Optional[bool] = OMIT,
        accept_dtmf: typing.Optional[bool] = OMIT,
        role: typing.Optional[str] = OMIT,
        streams: typing.Optional[typing.Sequence[AddRoomStream]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Add a leg to a room (auto-creates room if it doesn't exist). If the leg is already in a different room, it is atomically moved to the target room. A ringing inbound SIP leg is automatically answered before being added — in this case the response status is `adding` and the actual room join happens asynchronously, observable via `leg.joined_room`. Auto-answer failures surface as `leg.command_failed` with `command="add_to_room"`. Only the leg's primary audio stream joins by default; `streams` additionally mixes named secondary streams of the same leg into this room. A stream currently mixed elsewhere is moved here.

        Parameters
        ----------
        id : str
            Room ID

        leg_id : str
            ID of the leg to add

        mute : typing.Optional[bool]
            If set, apply this mute state to the leg atomically before it joins the mixer (no race where un-muted audio enters the mix). Omit to leave current state untouched (useful when moving between rooms).

        deaf : typing.Optional[bool]
            If set, apply this deaf state to the leg atomically before it joins the mixer. Omit to leave current state untouched.

        accept_dtmf : typing.Optional[bool]
            If set, control whether this leg receives DTMF digits broadcast from other legs in the same room. Omit to leave current state untouched (default for new legs is true).

        role : typing.Optional[str]
            If set, apply this routing role to the leg atomically before it joins the mixer. The room's routing matrix (see PUT /v1/rooms/{id}/routing) decides which other legs this leg hears and is heard by based on roles. Pass "" to clear the role (full mesh). Omit to leave the current role untouched.

        streams : typing.Optional[typing.Sequence[AddRoomStream]]
            Additional audio streams of the leg to mix into this room, each with its own routing role. Omit to add only the leg's primary stream. A stream already mixed elsewhere is moved here.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg added or moved

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.add_leg_to_room(
            id="id",
            leg_id="leg_id",
        )
        """
        _response = self._raw_client.add_leg_to_room(
            id,
            leg_id=leg_id,
            mute=mute,
            deaf=deaf,
            accept_dtmf=accept_dtmf,
            role=role,
            streams=streams,
            request_options=request_options,
        )
        return _response.data

    def remove_leg_from_room(
        self, id: str, leg_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        leg_id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg removed

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.remove_leg_from_room(
            id="id",
            leg_id="legID",
        )
        """
        _response = self._raw_client.remove_leg_from_room(id, leg_id, request_options=request_options)
        return _response.data

    def list_room_bridges(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BridgeView]:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BridgeView]
            Array of bridges (direction relative to the path room)

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.list_room_bridges(
            id="id",
        )
        """
        _response = self._raw_client.list_room_bridges(id, request_options=request_options)
        return _response.data

    def create_room_bridge(
        self,
        id_path_param: str,
        *,
        room_id: str,
        id: typing.Optional[str] = OMIT,
        direction: typing.Optional[CreateRoomBridgeRequestDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BridgeView:
        """
        Joins the room in the path with `room_id` so audio flows between their mixers. Both rooms must exist and share a sample rate. `direction` is relative to the room in the path: `bidirectional`, `send` (path room → other), `receive` (other → path room), or `none` (allocated but silent). Bridging rooms into a cycle with feedback-enabled directions causes audio feedback — use one-way directions to break loops.

        Parameters
        ----------
        id_path_param : str
            Room ID

        room_id : str
            The other room to join. Must use the same sample rate as the room in the path.

        id : typing.Optional[str]
            Custom bridge ID (auto-generated UUID if omitted)

        direction : typing.Optional[CreateRoomBridgeRequestDirection]
            Audio flow relative to the room in the path: bidirectional (both hear each other), send (path room → other only), receive (other → path room only), none (allocated but silent). Default: bidirectional.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.create_room_bridge(
            id_path_param="id",
            room_id="room_id",
        )
        """
        _response = self._raw_client.create_room_bridge(
            id_path_param, room_id=room_id, id=id, direction=direction, request_options=request_options
        )
        return _response.data

    def get_room_bridge(
        self, id: str, bridge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BridgeView:
        """
        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge details (direction relative to the path room)

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.get_room_bridge(
            id="id",
            bridge_id="bridgeID",
        )
        """
        _response = self._raw_client.get_room_bridge(id, bridge_id, request_options=request_options)
        return _response.data

    def delete_room_bridge(
        self, id: str, bridge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Bridge deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.delete_room_bridge(
            id="id",
            bridge_id="bridgeID",
        )
        """
        _response = self._raw_client.delete_room_bridge(id, bridge_id, request_options=request_options)
        return _response.data

    def update_room_bridge(
        self,
        id: str,
        bridge_id: str,
        *,
        direction: UpdateRoomBridgeRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BridgeView:
        """
        Live-updates the direction (relative to the room in the path) without interrupting audio.

        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        direction : UpdateRoomBridgeRequestDirection
            New audio flow relative to the room in the path: bidirectional, send, receive, or none.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge updated

        Examples
        --------
        from fern.rooms import UpdateRoomBridgeRequestDirection

        from fern import FernApi

        client = FernApi()
        client.rooms.update_room_bridge(
            id="id",
            bridge_id="bridgeID",
            direction=UpdateRoomBridgeRequestDirection.BIDIRECTIONAL,
        )
        """
        _response = self._raw_client.update_room_bridge(
            id, bridge_id, direction=direction, request_options=request_options
        )
        return _response.data

    def get_room_routing(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RoomRoutingView:
        """
        Returns the per-listener-role source whitelist used by the room's audio mixer. A listener role absent from the matrix defaults to full mesh (hears every other leg). A role with an empty `[]` list is an isolated listener that hears nothing.

        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Current matrix

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.get_room_routing(
            id="id",
        )
        """
        _response = self._raw_client.get_room_routing(id, request_options=request_options)
        return _response.data

    def set_room_routing(
        self,
        id: str,
        *,
        matrix: typing.Dict[str, typing.Sequence[str]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoomRoutingView:
        """
        Atomically replaces the room's audio routing matrix and recomputes every leg's per-listener source whitelist in one mixer-mutex acquisition. The next mix tick (≤ 20 ms) reflects the new routing. Roles are operator-supplied strings (e.g. "customer", "agent", "supervisor"). A leg with no role defaults to full mesh.

        Parameters
        ----------
        id : str
            Room ID

        matrix : typing.Dict[str, typing.Sequence[str]]
            Listener-role → list of allowed source roles. Omitted listener roles default to full mesh. Empty list = hears nothing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Updated matrix

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.set_room_routing(
            id="id",
            matrix={"key": ["value"]},
        )
        """
        _response = self._raw_client.set_room_routing(id, matrix=matrix, request_options=request_options)
        return _response.data

    def update_room_routing(
        self,
        id: str,
        *,
        updates: typing.Sequence[RoutingRowUpdate],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoomRoutingView:
        """
        Replaces the listed listener-role rows. Pass `"sources": null` on an update to clear that row back to full mesh.

        Parameters
        ----------
        id : str
            Room ID

        updates : typing.Sequence[RoutingRowUpdate]
            Per-listener-role row replacements applied as a single atomic update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Updated matrix

        Examples
        --------
        from fern import FernApi, RoutingRowUpdate

        client = FernApi()
        client.rooms.update_room_routing(
            id="id",
            updates=[
                RoutingRowUpdate(
                    listener_role="listener_role",
                    sources=["sources"],
                )
            ],
        )
        """
        _response = self._raw_client.update_room_routing(id, updates=updates, request_options=request_options)
        return _response.data

    def start_room_siprec(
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
        Originates a SIPREC recording session (RFC 7866) to the given recording server, offering one `sendonly` `m=audio` section per room participant and carrying an RFC 7865 metadata document that names each party and binds it to a section's `a=label`. Each participant's own audio is forked to its own section — not the room mix. Returns the resulting `siprec_out` leg; delete that leg to end the session. Requires `SIPREC_SRC_ENABLED=true`.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.start_room_siprec(
            id="id",
            srs_uri="srs_uri",
        )
        """
        _response = self._raw_client.start_room_siprec(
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

    def play_room(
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
            Room ID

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
        client.rooms.play_room(
            id="id",
            url="url",
            tone="tone",
            mime_type="mime_type",
            repeat=1,
            volume=1,
        )
        """
        _response = self._raw_client.play_room(
            id, url=url, tone=tone, mime_type=mime_type, repeat=repeat, volume=volume, request_options=request_options
        )
        return _response.data

    def stop_play_room(
        self, id: str, playback_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.stop_play_room(
            id="id",
            playback_id="playbackID",
        )
        """
        _response = self._raw_client.stop_play_room(id, playback_id, request_options=request_options)
        return _response.data

    def volume_play_room(
        self, id: str, playback_id: str, *, volume: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.volume_play_room(
            id="id",
            playback_id="playbackID",
            volume=1,
        )
        """
        _response = self._raw_client.volume_play_room(id, playback_id, volume=volume, request_options=request_options)
        return _response.data

    def tts_room(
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
        Synthesizes the provided text using the configured TTS provider and plays the audio into the room. When `TTS_CACHE_ENABLED=true`, identical requests (same text, voice, model, language, and prompt) are stored on disk in `TTS_CACHE_DIR` and persist across restarts, without calling the external provider.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.tts_room(
            id="id",
            text="text",
            voice="voice",
            model_id="model_id",
            volume=1,
        )
        """
        _response = self._raw_client.tts_room(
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

    def record_room(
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
        Records the full room mix at 16kHz, 16-bit, mono.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.record_room(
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
        _response = self._raw_client.record_room(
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

    def stop_record_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.stop_record_room(
            id="id",
        )
        """
        _response = self._raw_client.stop_record_room(id, request_options=request_options)
        return _response.data

    def pause_record_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Replaces the room mix with silence on the active recording until `/record/resume` is called. When multi-channel recording is active, every per-participant track is paused too (including tracks for participants who join while paused). Idempotent: returns `status: already_paused` when already paused.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.pause_record_room(
            id="id",
        )
        """
        _response = self._raw_client.pause_record_room(id, request_options=request_options)
        return _response.data

    def resume_record_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Resumes writing real audio after a prior `/record/pause`. Resumes every per-participant track if multi-channel recording is active. Idempotent.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.resume_record_room(
            id="id",
        )
        """
        _response = self._raw_client.resume_record_room(id, request_options=request_options)
        return _response.data

    def stt_room(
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
            Room ID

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
        client.rooms.stt_room(
            id="id",
            language="language",
            partial=True,
        )
        """
        _response = self._raw_client.stt_room(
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

    def stop_stt_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.stop_stt_room(
            id="id",
        )
        """
        _response = self._raw_client.stop_stt_room(id, request_options=request_options)
        return _response.data

    def agent_room_eleven_labs(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.agent_room_eleven_labs(
            id="id",
            agent_id="agent_id",
        )
        """
        _response = self._raw_client.agent_room_eleven_labs(
            id,
            agent_id=agent_id,
            first_message=first_message,
            language=language,
            dynamic_variables=dynamic_variables,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_room_vapi(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.agent_room_vapi(
            id="id",
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.agent_room_vapi(
            id,
            assistant_id=assistant_id,
            first_message=first_message,
            variable_values=variable_values,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_room_pipecat(
        self, id: str, *, websocket_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        The bot joins as a virtual participant via WebSocket, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.agent_room_pipecat(
            id="id",
            websocket_url="websocket_url",
        )
        """
        _response = self._raw_client.agent_room_pipecat(
            id, websocket_url=websocket_url, request_options=request_options
        )
        return _response.data

    def agent_room_deepgram(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.agent_room_deepgram(
            id="id",
        )
        """
        _response = self._raw_client.agent_room_deepgram(
            id,
            settings=settings,
            greeting=greeting,
            language=language,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    def agent_room_message(
        self, id: str, *, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends a context message or instruction to the running agent. Supported by Deepgram (InjectAgentMessage), Pipecat (TextFrame), and VAPI (control URL). Returns 501 for ElevenLabs.

        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.agent_room_message(
            id="id",
            message="message",
        )
        """
        _response = self._raw_client.agent_room_message(id, message=message, request_options=request_options)
        return _response.data

    def stop_agent_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
        client.rooms.stop_agent_room(
            id="id",
        )
        """
        _response = self._raw_client.stop_agent_room(id, request_options=request_options)
        return _response.data

    def ws_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Upgrades to a WebSocket connection and joins the room as a bidirectional audio participant. The client sends and receives 16kHz 16-bit signed little-endian PCM audio (mono), base64-encoded in JSON text frames. Each audio frame is 640 bytes (20ms).

        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.rooms.ws_room(
            id="id",
        )
        """
        _response = self._raw_client.ws_room(id, request_options=request_options)
        return _response.data


class AsyncRoomsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoomsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoomsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoomsClient
        """
        return self._raw_client

    async def list_rooms(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Room]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Room]
            Array of rooms

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.list_rooms()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_rooms(request_options=request_options)
        return _response.data

    async def create_room(
        self,
        *,
        id: str,
        webhook_url: typing.Optional[str] = OMIT,
        webhook_secret: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Room:
        """
        Parameters
        ----------
        id : str
            Custom room ID (auto-generated UUID if omitted)

        webhook_url : typing.Optional[str]
            Route all events for this room exclusively to this URL instead of global webhooks.

        webhook_secret : typing.Optional[str]
            HMAC-SHA256 signing secret for the per-room webhook.

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events for this room. Use to filter the WebSocket event stream by app.

        sample_rate : typing.Optional[int]
            Mixer sample rate in Hz. Allowed values: 8000, 16000, 48000. Default: 16000.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Room
            Room created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.create_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_room(
            id=id,
            webhook_url=webhook_url,
            webhook_secret=webhook_secret,
            app_id=app_id,
            sample_rate=sample_rate,
            request_options=request_options,
        )
        return _response.data

    async def get_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Room:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Room
            Room details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.get_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_room(id, request_options=request_options)
        return _response.data

    async def delete_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Room deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.delete_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_room(id, request_options=request_options)
        return _response.data

    async def add_leg_to_room(
        self,
        id: str,
        *,
        leg_id: str,
        mute: typing.Optional[bool] = OMIT,
        deaf: typing.Optional[bool] = OMIT,
        accept_dtmf: typing.Optional[bool] = OMIT,
        role: typing.Optional[str] = OMIT,
        streams: typing.Optional[typing.Sequence[AddRoomStream]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatusResponse:
        """
        Add a leg to a room (auto-creates room if it doesn't exist). If the leg is already in a different room, it is atomically moved to the target room. A ringing inbound SIP leg is automatically answered before being added — in this case the response status is `adding` and the actual room join happens asynchronously, observable via `leg.joined_room`. Auto-answer failures surface as `leg.command_failed` with `command="add_to_room"`. Only the leg's primary audio stream joins by default; `streams` additionally mixes named secondary streams of the same leg into this room. A stream currently mixed elsewhere is moved here.

        Parameters
        ----------
        id : str
            Room ID

        leg_id : str
            ID of the leg to add

        mute : typing.Optional[bool]
            If set, apply this mute state to the leg atomically before it joins the mixer (no race where un-muted audio enters the mix). Omit to leave current state untouched (useful when moving between rooms).

        deaf : typing.Optional[bool]
            If set, apply this deaf state to the leg atomically before it joins the mixer. Omit to leave current state untouched.

        accept_dtmf : typing.Optional[bool]
            If set, control whether this leg receives DTMF digits broadcast from other legs in the same room. Omit to leave current state untouched (default for new legs is true).

        role : typing.Optional[str]
            If set, apply this routing role to the leg atomically before it joins the mixer. The room's routing matrix (see PUT /v1/rooms/{id}/routing) decides which other legs this leg hears and is heard by based on roles. Pass "" to clear the role (full mesh). Omit to leave the current role untouched.

        streams : typing.Optional[typing.Sequence[AddRoomStream]]
            Additional audio streams of the leg to mix into this room, each with its own routing role. Omit to add only the leg's primary stream. A stream already mixed elsewhere is moved here.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg added or moved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.add_leg_to_room(
                id="id",
                leg_id="leg_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_leg_to_room(
            id,
            leg_id=leg_id,
            mute=mute,
            deaf=deaf,
            accept_dtmf=accept_dtmf,
            role=role,
            streams=streams,
            request_options=request_options,
        )
        return _response.data

    async def remove_leg_from_room(
        self, id: str, leg_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        leg_id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Leg removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.remove_leg_from_room(
                id="id",
                leg_id="legID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_leg_from_room(id, leg_id, request_options=request_options)
        return _response.data

    async def list_room_bridges(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BridgeView]:
        """
        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BridgeView]
            Array of bridges (direction relative to the path room)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.list_room_bridges(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_room_bridges(id, request_options=request_options)
        return _response.data

    async def create_room_bridge(
        self,
        id_path_param: str,
        *,
        room_id: str,
        id: typing.Optional[str] = OMIT,
        direction: typing.Optional[CreateRoomBridgeRequestDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BridgeView:
        """
        Joins the room in the path with `room_id` so audio flows between their mixers. Both rooms must exist and share a sample rate. `direction` is relative to the room in the path: `bidirectional`, `send` (path room → other), `receive` (other → path room), or `none` (allocated but silent). Bridging rooms into a cycle with feedback-enabled directions causes audio feedback — use one-way directions to break loops.

        Parameters
        ----------
        id_path_param : str
            Room ID

        room_id : str
            The other room to join. Must use the same sample rate as the room in the path.

        id : typing.Optional[str]
            Custom bridge ID (auto-generated UUID if omitted)

        direction : typing.Optional[CreateRoomBridgeRequestDirection]
            Audio flow relative to the room in the path: bidirectional (both hear each other), send (path room → other only), receive (other → path room only), none (allocated but silent). Default: bidirectional.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.create_room_bridge(
                id_path_param="id",
                room_id="room_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_room_bridge(
            id_path_param, room_id=room_id, id=id, direction=direction, request_options=request_options
        )
        return _response.data

    async def get_room_bridge(
        self, id: str, bridge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BridgeView:
        """
        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge details (direction relative to the path room)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.get_room_bridge(
                id="id",
                bridge_id="bridgeID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_room_bridge(id, bridge_id, request_options=request_options)
        return _response.data

    async def delete_room_bridge(
        self, id: str, bridge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Bridge deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.delete_room_bridge(
                id="id",
                bridge_id="bridgeID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_room_bridge(id, bridge_id, request_options=request_options)
        return _response.data

    async def update_room_bridge(
        self,
        id: str,
        bridge_id: str,
        *,
        direction: UpdateRoomBridgeRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BridgeView:
        """
        Live-updates the direction (relative to the room in the path) without interrupting audio.

        Parameters
        ----------
        id : str
            Room ID

        bridge_id : str

        direction : UpdateRoomBridgeRequestDirection
            New audio flow relative to the room in the path: bidirectional, send, receive, or none.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BridgeView
            Bridge updated

        Examples
        --------
        import asyncio

        from fern.rooms import UpdateRoomBridgeRequestDirection

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.update_room_bridge(
                id="id",
                bridge_id="bridgeID",
                direction=UpdateRoomBridgeRequestDirection.BIDIRECTIONAL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_room_bridge(
            id, bridge_id, direction=direction, request_options=request_options
        )
        return _response.data

    async def get_room_routing(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoomRoutingView:
        """
        Returns the per-listener-role source whitelist used by the room's audio mixer. A listener role absent from the matrix defaults to full mesh (hears every other leg). A role with an empty `[]` list is an isolated listener that hears nothing.

        Parameters
        ----------
        id : str
            Room ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Current matrix

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.get_room_routing(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_room_routing(id, request_options=request_options)
        return _response.data

    async def set_room_routing(
        self,
        id: str,
        *,
        matrix: typing.Dict[str, typing.Sequence[str]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoomRoutingView:
        """
        Atomically replaces the room's audio routing matrix and recomputes every leg's per-listener source whitelist in one mixer-mutex acquisition. The next mix tick (≤ 20 ms) reflects the new routing. Roles are operator-supplied strings (e.g. "customer", "agent", "supervisor"). A leg with no role defaults to full mesh.

        Parameters
        ----------
        id : str
            Room ID

        matrix : typing.Dict[str, typing.Sequence[str]]
            Listener-role → list of allowed source roles. Omitted listener roles default to full mesh. Empty list = hears nothing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Updated matrix

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.set_room_routing(
                id="id",
                matrix={"key": ["value"]},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_room_routing(id, matrix=matrix, request_options=request_options)
        return _response.data

    async def update_room_routing(
        self,
        id: str,
        *,
        updates: typing.Sequence[RoutingRowUpdate],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoomRoutingView:
        """
        Replaces the listed listener-role rows. Pass `"sources": null` on an update to clear that row back to full mesh.

        Parameters
        ----------
        id : str
            Room ID

        updates : typing.Sequence[RoutingRowUpdate]
            Per-listener-role row replacements applied as a single atomic update.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoomRoutingView
            Updated matrix

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoutingRowUpdate

        client = AsyncFernApi()


        async def main() -> None:
            await client.rooms.update_room_routing(
                id="id",
                updates=[
                    RoutingRowUpdate(
                        listener_role="listener_role",
                        sources=["sources"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_room_routing(id, updates=updates, request_options=request_options)
        return _response.data

    async def start_room_siprec(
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
        Originates a SIPREC recording session (RFC 7866) to the given recording server, offering one `sendonly` `m=audio` section per room participant and carrying an RFC 7865 metadata document that names each party and binds it to a section's `a=label`. Each participant's own audio is forked to its own section — not the room mix. Returns the resulting `siprec_out` leg; delete that leg to end the session. Requires `SIPREC_SRC_ENABLED=true`.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.start_room_siprec(
                id="id",
                srs_uri="srs_uri",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_room_siprec(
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

    async def play_room(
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
            Room ID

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
            await client.rooms.play_room(
                id="id",
                url="url",
                tone="tone",
                mime_type="mime_type",
                repeat=1,
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.play_room(
            id, url=url, tone=tone, mime_type=mime_type, repeat=repeat, volume=volume, request_options=request_options
        )
        return _response.data

    async def stop_play_room(
        self, id: str, playback_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.stop_play_room(
                id="id",
                playback_id="playbackID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_play_room(id, playback_id, request_options=request_options)
        return _response.data

    async def volume_play_room(
        self, id: str, playback_id: str, *, volume: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.volume_play_room(
                id="id",
                playback_id="playbackID",
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.volume_play_room(
            id, playback_id, volume=volume, request_options=request_options
        )
        return _response.data

    async def tts_room(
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
        Synthesizes the provided text using the configured TTS provider and plays the audio into the room. When `TTS_CACHE_ENABLED=true`, identical requests (same text, voice, model, language, and prompt) are stored on disk in `TTS_CACHE_DIR` and persist across restarts, without calling the external provider.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.tts_room(
                id="id",
                text="text",
                voice="voice",
                model_id="model_id",
                volume=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.tts_room(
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

    async def record_room(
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
        Records the full room mix at 16kHz, 16-bit, mono.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.record_room(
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
        _response = await self._raw_client.record_room(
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

    async def stop_record_room(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.stop_record_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_record_room(id, request_options=request_options)
        return _response.data

    async def pause_record_room(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Replaces the room mix with silence on the active recording until `/record/resume` is called. When multi-channel recording is active, every per-participant track is paused too (including tracks for participants who join while paused). Idempotent: returns `status: already_paused` when already paused.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.pause_record_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_record_room(id, request_options=request_options)
        return _response.data

    async def resume_record_room(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Resumes writing real audio after a prior `/record/pause`. Resumes every per-participant track if multi-channel recording is active. Idempotent.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.resume_record_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_record_room(id, request_options=request_options)
        return _response.data

    async def stt_room(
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
            Room ID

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
            await client.rooms.stt_room(
                id="id",
                language="language",
                partial=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stt_room(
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

    async def stop_stt_room(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.stop_stt_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_stt_room(id, request_options=request_options)
        return _response.data

    async def agent_room_eleven_labs(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.agent_room_eleven_labs(
                id="id",
                agent_id="agent_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_room_eleven_labs(
            id,
            agent_id=agent_id,
            first_message=first_message,
            language=language,
            dynamic_variables=dynamic_variables,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_room_vapi(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.agent_room_vapi(
                id="id",
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_room_vapi(
            id,
            assistant_id=assistant_id,
            first_message=first_message,
            variable_values=variable_values,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_room_pipecat(
        self, id: str, *, websocket_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        The bot joins as a virtual participant via WebSocket, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.agent_room_pipecat(
                id="id",
                websocket_url="websocket_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_room_pipecat(
            id, websocket_url=websocket_url, request_options=request_options
        )
        return _response.data

    async def agent_room_deepgram(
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
        The agent joins as a virtual participant, hearing all participants (mixed-minus-self) and speaking to everyone.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.agent_room_deepgram(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_room_deepgram(
            id,
            settings=settings,
            greeting=greeting,
            language=language,
            api_key=api_key,
            request_options=request_options,
        )
        return _response.data

    async def agent_room_message(
        self, id: str, *, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Sends a context message or instruction to the running agent. Supported by Deepgram (InjectAgentMessage), Pipecat (TextFrame), and VAPI (control URL). Returns 501 for ElevenLabs.

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.agent_room_message(
                id="id",
                message="message",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.agent_room_message(id, message=message, request_options=request_options)
        return _response.data

    async def stop_agent_room(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.stop_agent_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_agent_room(id, request_options=request_options)
        return _response.data

    async def ws_room(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Upgrades to a WebSocket connection and joins the room as a bidirectional audio participant. The client sends and receives 16kHz 16-bit signed little-endian PCM audio (mono), base64-encoded in JSON text frames. Each audio frame is 640 bytes (20ms).

        Parameters
        ----------
        id : str
            Room ID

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
            await client.rooms.ws_room(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ws_room(id, request_options=request_options)
        return _response.data
