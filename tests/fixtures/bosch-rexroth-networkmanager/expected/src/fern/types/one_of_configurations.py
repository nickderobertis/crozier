

import typing

from .eappeap_config import EappeapConfig
from .eaptls_config import EaptlsConfig
from .eapttls_config import EapttlsConfig
from .open_wifi_config import OpenWifiConfig
from .psk_config import PskConfig

OneOfConfigurations = typing.Union[EappeapConfig, EapttlsConfig, EaptlsConfig, PskConfig, OpenWifiConfig]
