

import typing

from ...types.page_data_widgets_bundle import PageDataWidgetsBundle
from ...types.widgets_bundle import WidgetsBundle

GetWidgetsBundlesResponse = typing.Union[PageDataWidgetsBundle, typing.List[WidgetsBundle]]
