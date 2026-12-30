



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_native_audio_info_response import GetNativeAudioInfoResponse
    from .get_native_audio_metrics_response import GetNativeAudioMetricsResponse
    from .list_native_audio_devices_request_refresh import ListNativeAudioDevicesRequestRefresh
    from .list_native_audio_devices_response import ListNativeAudioDevicesResponse
    from .probe_native_audio_response import ProbeNativeAudioResponse
    from .probe_native_audio_response_product import ProbeNativeAudioResponseProduct
    from .set_native_audio_fx_chain_request_items_item import SetNativeAudioFxChainRequestItemsItem
    from .set_native_audio_fx_chain_response import SetNativeAudioFxChainResponse
    from .start_native_audio_response import StartNativeAudioResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetNativeAudioInfoResponse": ".get_native_audio_info_response",
    "GetNativeAudioMetricsResponse": ".get_native_audio_metrics_response",
    "ListNativeAudioDevicesRequestRefresh": ".list_native_audio_devices_request_refresh",
    "ListNativeAudioDevicesResponse": ".list_native_audio_devices_response",
    "ProbeNativeAudioResponse": ".probe_native_audio_response",
    "ProbeNativeAudioResponseProduct": ".probe_native_audio_response_product",
    "SetNativeAudioFxChainRequestItemsItem": ".set_native_audio_fx_chain_request_items_item",
    "SetNativeAudioFxChainResponse": ".set_native_audio_fx_chain_response",
    "StartNativeAudioResponse": ".start_native_audio_response",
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
    "GetNativeAudioInfoResponse",
    "GetNativeAudioMetricsResponse",
    "ListNativeAudioDevicesRequestRefresh",
    "ListNativeAudioDevicesResponse",
    "ProbeNativeAudioResponse",
    "ProbeNativeAudioResponseProduct",
    "SetNativeAudioFxChainRequestItemsItem",
    "SetNativeAudioFxChainResponse",
    "StartNativeAudioResponse",
]
