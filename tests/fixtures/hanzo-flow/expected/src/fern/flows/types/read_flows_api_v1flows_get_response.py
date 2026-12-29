

import typing

from ...types.flow_header import FlowHeader
from ...types.flow_read import FlowRead
from ...types.page_flow_read_output import PageFlowReadOutput

ReadFlowsApiV1FlowsGetResponse = typing.Union[typing.List[FlowRead], PageFlowReadOutput, typing.List[FlowHeader]]
