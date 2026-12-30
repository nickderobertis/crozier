



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .sing_voice_request_melody_item import SingVoiceRequestMelodyItem
    from .sing_voice_request_voice import SingVoiceRequestVoice
    from .synthesize_voice_request_voice import SynthesizeVoiceRequestVoice
    from .voice_ace_step_generate_song_response import VoiceAceStepGenerateSongResponse
    from .voice_ace_step_list_loras_response import VoiceAceStepListLorasResponse
    from .voice_ace_step_list_loras_response_loras_item import VoiceAceStepListLorasResponseLorasItem
    from .voice_ace_step_list_loras_response_loras_item_ckpts_item import (
        VoiceAceStepListLorasResponseLorasItemCkptsItem,
    )
    from .voice_clap_embed_request_device import VoiceClapEmbedRequestDevice
    from .voice_clap_embed_response import VoiceClapEmbedResponse
    from .voice_demucs_separate_response import VoiceDemucsSeparateResponse
    from .voice_engine_command_request_engine_id import VoiceEngineCommandRequestEngineId
    from .voice_list_engines_response import VoiceListEnginesResponse
    from .voice_list_voices_response import VoiceListVoicesResponse
    from .voice_rvc_convert_response import VoiceRvcConvertResponse
    from .voice_rvc_list_models_response import VoiceRvcListModelsResponse
    from .voice_rvc_list_models_response_models_item import VoiceRvcListModelsResponseModelsItem
    from .voice_sing_request_melody_item import VoiceSingRequestMelodyItem
    from .voice_stage_sample_response import VoiceStageSampleResponse
_dynamic_imports: typing.Dict[str, str] = {
    "SingVoiceRequestMelodyItem": ".sing_voice_request_melody_item",
    "SingVoiceRequestVoice": ".sing_voice_request_voice",
    "SynthesizeVoiceRequestVoice": ".synthesize_voice_request_voice",
    "VoiceAceStepGenerateSongResponse": ".voice_ace_step_generate_song_response",
    "VoiceAceStepListLorasResponse": ".voice_ace_step_list_loras_response",
    "VoiceAceStepListLorasResponseLorasItem": ".voice_ace_step_list_loras_response_loras_item",
    "VoiceAceStepListLorasResponseLorasItemCkptsItem": ".voice_ace_step_list_loras_response_loras_item_ckpts_item",
    "VoiceClapEmbedRequestDevice": ".voice_clap_embed_request_device",
    "VoiceClapEmbedResponse": ".voice_clap_embed_response",
    "VoiceDemucsSeparateResponse": ".voice_demucs_separate_response",
    "VoiceEngineCommandRequestEngineId": ".voice_engine_command_request_engine_id",
    "VoiceListEnginesResponse": ".voice_list_engines_response",
    "VoiceListVoicesResponse": ".voice_list_voices_response",
    "VoiceRvcConvertResponse": ".voice_rvc_convert_response",
    "VoiceRvcListModelsResponse": ".voice_rvc_list_models_response",
    "VoiceRvcListModelsResponseModelsItem": ".voice_rvc_list_models_response_models_item",
    "VoiceSingRequestMelodyItem": ".voice_sing_request_melody_item",
    "VoiceStageSampleResponse": ".voice_stage_sample_response",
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
    "SingVoiceRequestMelodyItem",
    "SingVoiceRequestVoice",
    "SynthesizeVoiceRequestVoice",
    "VoiceAceStepGenerateSongResponse",
    "VoiceAceStepListLorasResponse",
    "VoiceAceStepListLorasResponseLorasItem",
    "VoiceAceStepListLorasResponseLorasItemCkptsItem",
    "VoiceClapEmbedRequestDevice",
    "VoiceClapEmbedResponse",
    "VoiceDemucsSeparateResponse",
    "VoiceEngineCommandRequestEngineId",
    "VoiceListEnginesResponse",
    "VoiceListVoicesResponse",
    "VoiceRvcConvertResponse",
    "VoiceRvcListModelsResponse",
    "VoiceRvcListModelsResponseModelsItem",
    "VoiceSingRequestMelodyItem",
    "VoiceStageSampleResponse",
]
