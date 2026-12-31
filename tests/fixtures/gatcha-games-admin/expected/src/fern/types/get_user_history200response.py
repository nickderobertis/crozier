

import typing

from .history_list_bundle import HistoryListBundle
from .history_list_ingame import HistoryListIngame

GetUserHistory200Response = typing.Union[HistoryListIngame, HistoryListBundle]
