



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_room_stream import AddRoomStream
    from .agent_message_request import AgentMessageRequest
    from .amd_params import AmdParams
    from .answer_leg_stream import AnswerLegStream
    from .bridge_view import BridgeView
    from .bridge_view_direction import BridgeViewDirection
    from .challenge_request import ChallengeRequest
    from .channel_info import ChannelInfo
    from .create_leg_stream import CreateLegStream
    from .create_leg_stream_content import CreateLegStreamContent
    from .create_leg_stream_direction import CreateLegStreamDirection
    from .create_trunk_response import CreateTrunkResponse
    from .deepgram_agent_request import DeepgramAgentRequest
    from .eleven_labs_agent_request import ElevenLabsAgentRequest
    from .error import Error
    from .ice_candidate_init import IceCandidateInit
    from .ipip_trunk_spec import IpipTrunkSpec
    from .ipip_trunk_view import IpipTrunkView
    from .leg import Leg
    from .leg_state import LegState
    from .leg_stream_view import LegStreamView
    from .leg_stream_view_desired_direction import LegStreamViewDesiredDirection
    from .leg_stream_view_direction import LegStreamViewDirection
    from .leg_stream_view_state import LegStreamViewState
    from .leg_type import LegType
    from .live_kit_params import LiveKitParams
    from .live_kit_permissions import LiveKitPermissions
    from .offered_codec import OfferedCodec
    from .participant_info import ParticipantInfo
    from .pipecat_agent_request import PipecatAgentRequest
    from .playback_request import PlaybackRequest
    from .recording_request import RecordingRequest
    from .recording_request_storage import RecordingRequestStorage
    from .registration_view import RegistrationView
    from .registrations_response import RegistrationsResponse
    from .room import Room
    from .room_routing_view import RoomRoutingView
    from .routing_row_update import RoutingRowUpdate
    from .sip_auth import SipAuth
    from .sip_register_trunk_spec import SipRegisterTrunkSpec
    from .sip_register_trunk_view import SipRegisterTrunkView
    from .siprec_participant_view import SiprecParticipantView
    from .siprec_session_view import SiprecSessionView
    from .siprec_session_view_data_mode import SiprecSessionViewDataMode
    from .siprec_stream import SiprecStream
    from .siprec_stream_view import SiprecStreamView
    from .siprec_stream_view_direction import SiprecStreamViewDirection
    from .start_siprec_request import StartSiprecRequest
    from .status_response import StatusResponse
    from .stt_request import SttRequest
    from .stt_request_provider import SttRequestProvider
    from .stt_word import SttWord
    from .trunk_view import TrunkView
    from .trunks_list_response import TrunksListResponse
    from .tts_request import TtsRequest
    from .tts_request_provider import TtsRequestProvider
    from .vapi_agent_request import VapiAgentRequest
    from .volume_request import VolumeRequest
    from .web_rtc_candidates_result import WebRtcCandidatesResult
    from .web_rtc_offer_result import WebRtcOfferResult
    from .webhook_event import WebhookEvent
    from .webhook_event_type import WebhookEventType
_dynamic_imports: typing.Dict[str, str] = {
    "AddRoomStream": ".add_room_stream",
    "AgentMessageRequest": ".agent_message_request",
    "AmdParams": ".amd_params",
    "AnswerLegStream": ".answer_leg_stream",
    "BridgeView": ".bridge_view",
    "BridgeViewDirection": ".bridge_view_direction",
    "ChallengeRequest": ".challenge_request",
    "ChannelInfo": ".channel_info",
    "CreateLegStream": ".create_leg_stream",
    "CreateLegStreamContent": ".create_leg_stream_content",
    "CreateLegStreamDirection": ".create_leg_stream_direction",
    "CreateTrunkResponse": ".create_trunk_response",
    "DeepgramAgentRequest": ".deepgram_agent_request",
    "ElevenLabsAgentRequest": ".eleven_labs_agent_request",
    "Error": ".error",
    "IceCandidateInit": ".ice_candidate_init",
    "IpipTrunkSpec": ".ipip_trunk_spec",
    "IpipTrunkView": ".ipip_trunk_view",
    "Leg": ".leg",
    "LegState": ".leg_state",
    "LegStreamView": ".leg_stream_view",
    "LegStreamViewDesiredDirection": ".leg_stream_view_desired_direction",
    "LegStreamViewDirection": ".leg_stream_view_direction",
    "LegStreamViewState": ".leg_stream_view_state",
    "LegType": ".leg_type",
    "LiveKitParams": ".live_kit_params",
    "LiveKitPermissions": ".live_kit_permissions",
    "OfferedCodec": ".offered_codec",
    "ParticipantInfo": ".participant_info",
    "PipecatAgentRequest": ".pipecat_agent_request",
    "PlaybackRequest": ".playback_request",
    "RecordingRequest": ".recording_request",
    "RecordingRequestStorage": ".recording_request_storage",
    "RegistrationView": ".registration_view",
    "RegistrationsResponse": ".registrations_response",
    "Room": ".room",
    "RoomRoutingView": ".room_routing_view",
    "RoutingRowUpdate": ".routing_row_update",
    "SipAuth": ".sip_auth",
    "SipRegisterTrunkSpec": ".sip_register_trunk_spec",
    "SipRegisterTrunkView": ".sip_register_trunk_view",
    "SiprecParticipantView": ".siprec_participant_view",
    "SiprecSessionView": ".siprec_session_view",
    "SiprecSessionViewDataMode": ".siprec_session_view_data_mode",
    "SiprecStream": ".siprec_stream",
    "SiprecStreamView": ".siprec_stream_view",
    "SiprecStreamViewDirection": ".siprec_stream_view_direction",
    "StartSiprecRequest": ".start_siprec_request",
    "StatusResponse": ".status_response",
    "SttRequest": ".stt_request",
    "SttRequestProvider": ".stt_request_provider",
    "SttWord": ".stt_word",
    "TrunkView": ".trunk_view",
    "TrunksListResponse": ".trunks_list_response",
    "TtsRequest": ".tts_request",
    "TtsRequestProvider": ".tts_request_provider",
    "VapiAgentRequest": ".vapi_agent_request",
    "VolumeRequest": ".volume_request",
    "WebRtcCandidatesResult": ".web_rtc_candidates_result",
    "WebRtcOfferResult": ".web_rtc_offer_result",
    "WebhookEvent": ".webhook_event",
    "WebhookEventType": ".webhook_event_type",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AddRoomStream",
    "AgentMessageRequest",
    "AmdParams",
    "AnswerLegStream",
    "BridgeView",
    "BridgeViewDirection",
    "ChallengeRequest",
    "ChannelInfo",
    "CreateLegStream",
    "CreateLegStreamContent",
    "CreateLegStreamDirection",
    "CreateTrunkResponse",
    "DeepgramAgentRequest",
    "ElevenLabsAgentRequest",
    "Error",
    "IceCandidateInit",
    "IpipTrunkSpec",
    "IpipTrunkView",
    "Leg",
    "LegState",
    "LegStreamView",
    "LegStreamViewDesiredDirection",
    "LegStreamViewDirection",
    "LegStreamViewState",
    "LegType",
    "LiveKitParams",
    "LiveKitPermissions",
    "OfferedCodec",
    "ParticipantInfo",
    "PipecatAgentRequest",
    "PlaybackRequest",
    "RecordingRequest",
    "RecordingRequestStorage",
    "RegistrationView",
    "RegistrationsResponse",
    "Room",
    "RoomRoutingView",
    "RoutingRowUpdate",
    "SipAuth",
    "SipRegisterTrunkSpec",
    "SipRegisterTrunkView",
    "SiprecParticipantView",
    "SiprecSessionView",
    "SiprecSessionViewDataMode",
    "SiprecStream",
    "SiprecStreamView",
    "SiprecStreamViewDirection",
    "StartSiprecRequest",
    "StatusResponse",
    "SttRequest",
    "SttRequestProvider",
    "SttWord",
    "TrunkView",
    "TrunksListResponse",
    "TtsRequest",
    "TtsRequestProvider",
    "VapiAgentRequest",
    "VolumeRequest",
    "WebRtcCandidatesResult",
    "WebRtcOfferResult",
    "WebhookEvent",
    "WebhookEventType",
]
