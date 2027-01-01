

import typing

from .topology_render_css import TopologyRenderCss
from .topology_render_root_sheet_id import TopologyRenderRootSheetId

TopologyRender = typing.Union[TopologyRenderCss, TopologyRenderRootSheetId]
