

import typing

from .get_api_v2updater_state_response_five import GetApiV2UpdaterStateResponseFive
from .get_api_v2updater_state_response_four import GetApiV2UpdaterStateResponseFour
from .get_api_v2updater_state_response_one import GetApiV2UpdaterStateResponseOne
from .get_api_v2updater_state_response_six import GetApiV2UpdaterStateResponseSix
from .get_api_v2updater_state_response_three import GetApiV2UpdaterStateResponseThree
from .get_api_v2updater_state_response_two import GetApiV2UpdaterStateResponseTwo

GetApiV2UpdaterStateResponse = typing.Union[
    GetApiV2UpdaterStateResponseOne,
    GetApiV2UpdaterStateResponseTwo,
    GetApiV2UpdaterStateResponseThree,
    GetApiV2UpdaterStateResponseFour,
    GetApiV2UpdaterStateResponseFive,
    GetApiV2UpdaterStateResponseSix,
]
