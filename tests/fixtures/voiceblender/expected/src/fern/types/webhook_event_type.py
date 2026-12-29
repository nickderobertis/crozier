

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEventType(enum.StrEnum):
    LEG_RINGING = "leg.ringing"
    LEG_EARLY_MEDIA = "leg.early_media"
    LEG_CONNECTED = "leg.connected"
    LEG_DISCONNECTED = "leg.disconnected"
    LEG_JOINED_ROOM = "leg.joined_room"
    LEG_LEFT_ROOM = "leg.left_room"
    LEG_MUTED = "leg.muted"
    LEG_UNMUTED = "leg.unmuted"
    LEG_DEAF = "leg.deaf"
    LEG_UNDEAF = "leg.undeaf"
    LEG_HOLD = "leg.hold"
    LEG_UNHOLD = "leg.unhold"
    LEG_COMMAND_FAILED = "leg.command_failed"
    LEG_STREAM_ADDED = "leg.stream_added"
    LEG_STREAM_REMOVED = "leg.stream_removed"
    LEG_STREAM_REJECTED = "leg.stream_rejected"
    LEG_STREAM_FAILED = "leg.stream_failed"
    LEG_STREAM_ROOM_CHANGED = "leg.stream_room_changed"
    LEG_STREAM_ROLE_CHANGED = "leg.stream_role_changed"
    SIPREC_SESSION_STARTED = "siprec.session_started"
    SIPREC_SESSION_ENDED = "siprec.session_ended"
    SIPREC_METADATA_UPDATED = "siprec.metadata_updated"
    SIPREC_PARTICIPANT_JOINED = "siprec.participant_joined"
    SIPREC_PARTICIPANT_LEFT = "siprec.participant_left"
    DTMF_RECEIVED = "dtmf.received"
    RTT_RECEIVED = "rtt.received"
    SPEAKING_STARTED = "speaking.started"
    SPEAKING_STOPPED = "speaking.stopped"
    PLAYBACK_STARTED = "playback.started"
    PLAYBACK_FINISHED = "playback.finished"
    PLAYBACK_ERROR = "playback.error"
    TTS_STARTED = "tts.started"
    TTS_FINISHED = "tts.finished"
    TTS_ERROR = "tts.error"
    TTS_STAGED = "tts.staged"
    TTS_DISCARDED = "tts.discarded"
    RECORDING_STARTED = "recording.started"
    RECORDING_FINISHED = "recording.finished"
    RECORDING_PAUSED = "recording.paused"
    RECORDING_RESUMED = "recording.resumed"
    LEG_TRANSFER_INITIATED = "leg.transfer_initiated"
    LEG_TRANSFER_REQUESTED = "leg.transfer_requested"
    LEG_TRANSFER_PROGRESS = "leg.transfer_progress"
    LEG_TRANSFER_COMPLETED = "leg.transfer_completed"
    LEG_TRANSFER_FAILED = "leg.transfer_failed"
    ROOM_CREATED = "room.created"
    ROOM_DELETED = "room.deleted"
    ROOM_BRIDGED = "room.bridged"
    ROOM_BRIDGE_UPDATED = "room.bridge_updated"
    ROOM_UNBRIDGED = "room.unbridged"
    ROOM_ROUTING_CHANGED = "room.routing_changed"
    LEG_ROLE_CHANGED = "leg.role_changed"
    STT_TEXT = "stt.text"
    STT_TURN = "stt.turn"
    AGENT_CONNECTED = "agent.connected"
    AGENT_DISCONNECTED = "agent.disconnected"
    AGENT_USER_TRANSCRIPT = "agent.user_transcript"
    AGENT_AGENT_RESPONSE = "agent.agent_response"
    AMD_RESULT = "amd.result"
    AMD_BEEP = "amd.beep"
    SIP_REGISTRATION_ATTEMPT = "sip.registration_attempt"
    SIP_REGISTRATION_ACTIVE = "sip.registration_active"
    SIP_REGISTRATION_EXPIRED = "sip.registration_expired"
    SIP_OUTBOUND_REGISTRATION_ACTIVE = "sip.outbound_registration_active"
    SIP_OUTBOUND_REGISTRATION_FAILED = "sip.outbound_registration_failed"
    SIP_OUTBOUND_REGISTRATION_EXPIRED = "sip.outbound_registration_expired"

    def visit(
        self,
        leg_ringing: typing.Callable[[], T_Result],
        leg_early_media: typing.Callable[[], T_Result],
        leg_connected: typing.Callable[[], T_Result],
        leg_disconnected: typing.Callable[[], T_Result],
        leg_joined_room: typing.Callable[[], T_Result],
        leg_left_room: typing.Callable[[], T_Result],
        leg_muted: typing.Callable[[], T_Result],
        leg_unmuted: typing.Callable[[], T_Result],
        leg_deaf: typing.Callable[[], T_Result],
        leg_undeaf: typing.Callable[[], T_Result],
        leg_hold: typing.Callable[[], T_Result],
        leg_unhold: typing.Callable[[], T_Result],
        leg_command_failed: typing.Callable[[], T_Result],
        leg_stream_added: typing.Callable[[], T_Result],
        leg_stream_removed: typing.Callable[[], T_Result],
        leg_stream_rejected: typing.Callable[[], T_Result],
        leg_stream_failed: typing.Callable[[], T_Result],
        leg_stream_room_changed: typing.Callable[[], T_Result],
        leg_stream_role_changed: typing.Callable[[], T_Result],
        siprec_session_started: typing.Callable[[], T_Result],
        siprec_session_ended: typing.Callable[[], T_Result],
        siprec_metadata_updated: typing.Callable[[], T_Result],
        siprec_participant_joined: typing.Callable[[], T_Result],
        siprec_participant_left: typing.Callable[[], T_Result],
        dtmf_received: typing.Callable[[], T_Result],
        rtt_received: typing.Callable[[], T_Result],
        speaking_started: typing.Callable[[], T_Result],
        speaking_stopped: typing.Callable[[], T_Result],
        playback_started: typing.Callable[[], T_Result],
        playback_finished: typing.Callable[[], T_Result],
        playback_error: typing.Callable[[], T_Result],
        tts_started: typing.Callable[[], T_Result],
        tts_finished: typing.Callable[[], T_Result],
        tts_error: typing.Callable[[], T_Result],
        tts_staged: typing.Callable[[], T_Result],
        tts_discarded: typing.Callable[[], T_Result],
        recording_started: typing.Callable[[], T_Result],
        recording_finished: typing.Callable[[], T_Result],
        recording_paused: typing.Callable[[], T_Result],
        recording_resumed: typing.Callable[[], T_Result],
        leg_transfer_initiated: typing.Callable[[], T_Result],
        leg_transfer_requested: typing.Callable[[], T_Result],
        leg_transfer_progress: typing.Callable[[], T_Result],
        leg_transfer_completed: typing.Callable[[], T_Result],
        leg_transfer_failed: typing.Callable[[], T_Result],
        room_created: typing.Callable[[], T_Result],
        room_deleted: typing.Callable[[], T_Result],
        room_bridged: typing.Callable[[], T_Result],
        room_bridge_updated: typing.Callable[[], T_Result],
        room_unbridged: typing.Callable[[], T_Result],
        room_routing_changed: typing.Callable[[], T_Result],
        leg_role_changed: typing.Callable[[], T_Result],
        stt_text: typing.Callable[[], T_Result],
        stt_turn: typing.Callable[[], T_Result],
        agent_connected: typing.Callable[[], T_Result],
        agent_disconnected: typing.Callable[[], T_Result],
        agent_user_transcript: typing.Callable[[], T_Result],
        agent_agent_response: typing.Callable[[], T_Result],
        amd_result: typing.Callable[[], T_Result],
        amd_beep: typing.Callable[[], T_Result],
        sip_registration_attempt: typing.Callable[[], T_Result],
        sip_registration_active: typing.Callable[[], T_Result],
        sip_registration_expired: typing.Callable[[], T_Result],
        sip_outbound_registration_active: typing.Callable[[], T_Result],
        sip_outbound_registration_failed: typing.Callable[[], T_Result],
        sip_outbound_registration_expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookEventType.LEG_RINGING:
            return leg_ringing()
        if self is WebhookEventType.LEG_EARLY_MEDIA:
            return leg_early_media()
        if self is WebhookEventType.LEG_CONNECTED:
            return leg_connected()
        if self is WebhookEventType.LEG_DISCONNECTED:
            return leg_disconnected()
        if self is WebhookEventType.LEG_JOINED_ROOM:
            return leg_joined_room()
        if self is WebhookEventType.LEG_LEFT_ROOM:
            return leg_left_room()
        if self is WebhookEventType.LEG_MUTED:
            return leg_muted()
        if self is WebhookEventType.LEG_UNMUTED:
            return leg_unmuted()
        if self is WebhookEventType.LEG_DEAF:
            return leg_deaf()
        if self is WebhookEventType.LEG_UNDEAF:
            return leg_undeaf()
        if self is WebhookEventType.LEG_HOLD:
            return leg_hold()
        if self is WebhookEventType.LEG_UNHOLD:
            return leg_unhold()
        if self is WebhookEventType.LEG_COMMAND_FAILED:
            return leg_command_failed()
        if self is WebhookEventType.LEG_STREAM_ADDED:
            return leg_stream_added()
        if self is WebhookEventType.LEG_STREAM_REMOVED:
            return leg_stream_removed()
        if self is WebhookEventType.LEG_STREAM_REJECTED:
            return leg_stream_rejected()
        if self is WebhookEventType.LEG_STREAM_FAILED:
            return leg_stream_failed()
        if self is WebhookEventType.LEG_STREAM_ROOM_CHANGED:
            return leg_stream_room_changed()
        if self is WebhookEventType.LEG_STREAM_ROLE_CHANGED:
            return leg_stream_role_changed()
        if self is WebhookEventType.SIPREC_SESSION_STARTED:
            return siprec_session_started()
        if self is WebhookEventType.SIPREC_SESSION_ENDED:
            return siprec_session_ended()
        if self is WebhookEventType.SIPREC_METADATA_UPDATED:
            return siprec_metadata_updated()
        if self is WebhookEventType.SIPREC_PARTICIPANT_JOINED:
            return siprec_participant_joined()
        if self is WebhookEventType.SIPREC_PARTICIPANT_LEFT:
            return siprec_participant_left()
        if self is WebhookEventType.DTMF_RECEIVED:
            return dtmf_received()
        if self is WebhookEventType.RTT_RECEIVED:
            return rtt_received()
        if self is WebhookEventType.SPEAKING_STARTED:
            return speaking_started()
        if self is WebhookEventType.SPEAKING_STOPPED:
            return speaking_stopped()
        if self is WebhookEventType.PLAYBACK_STARTED:
            return playback_started()
        if self is WebhookEventType.PLAYBACK_FINISHED:
            return playback_finished()
        if self is WebhookEventType.PLAYBACK_ERROR:
            return playback_error()
        if self is WebhookEventType.TTS_STARTED:
            return tts_started()
        if self is WebhookEventType.TTS_FINISHED:
            return tts_finished()
        if self is WebhookEventType.TTS_ERROR:
            return tts_error()
        if self is WebhookEventType.TTS_STAGED:
            return tts_staged()
        if self is WebhookEventType.TTS_DISCARDED:
            return tts_discarded()
        if self is WebhookEventType.RECORDING_STARTED:
            return recording_started()
        if self is WebhookEventType.RECORDING_FINISHED:
            return recording_finished()
        if self is WebhookEventType.RECORDING_PAUSED:
            return recording_paused()
        if self is WebhookEventType.RECORDING_RESUMED:
            return recording_resumed()
        if self is WebhookEventType.LEG_TRANSFER_INITIATED:
            return leg_transfer_initiated()
        if self is WebhookEventType.LEG_TRANSFER_REQUESTED:
            return leg_transfer_requested()
        if self is WebhookEventType.LEG_TRANSFER_PROGRESS:
            return leg_transfer_progress()
        if self is WebhookEventType.LEG_TRANSFER_COMPLETED:
            return leg_transfer_completed()
        if self is WebhookEventType.LEG_TRANSFER_FAILED:
            return leg_transfer_failed()
        if self is WebhookEventType.ROOM_CREATED:
            return room_created()
        if self is WebhookEventType.ROOM_DELETED:
            return room_deleted()
        if self is WebhookEventType.ROOM_BRIDGED:
            return room_bridged()
        if self is WebhookEventType.ROOM_BRIDGE_UPDATED:
            return room_bridge_updated()
        if self is WebhookEventType.ROOM_UNBRIDGED:
            return room_unbridged()
        if self is WebhookEventType.ROOM_ROUTING_CHANGED:
            return room_routing_changed()
        if self is WebhookEventType.LEG_ROLE_CHANGED:
            return leg_role_changed()
        if self is WebhookEventType.STT_TEXT:
            return stt_text()
        if self is WebhookEventType.STT_TURN:
            return stt_turn()
        if self is WebhookEventType.AGENT_CONNECTED:
            return agent_connected()
        if self is WebhookEventType.AGENT_DISCONNECTED:
            return agent_disconnected()
        if self is WebhookEventType.AGENT_USER_TRANSCRIPT:
            return agent_user_transcript()
        if self is WebhookEventType.AGENT_AGENT_RESPONSE:
            return agent_agent_response()
        if self is WebhookEventType.AMD_RESULT:
            return amd_result()
        if self is WebhookEventType.AMD_BEEP:
            return amd_beep()
        if self is WebhookEventType.SIP_REGISTRATION_ATTEMPT:
            return sip_registration_attempt()
        if self is WebhookEventType.SIP_REGISTRATION_ACTIVE:
            return sip_registration_active()
        if self is WebhookEventType.SIP_REGISTRATION_EXPIRED:
            return sip_registration_expired()
        if self is WebhookEventType.SIP_OUTBOUND_REGISTRATION_ACTIVE:
            return sip_outbound_registration_active()
        if self is WebhookEventType.SIP_OUTBOUND_REGISTRATION_FAILED:
            return sip_outbound_registration_failed()
        if self is WebhookEventType.SIP_OUTBOUND_REGISTRATION_EXPIRED:
            return sip_outbound_registration_expired()
