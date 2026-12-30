

import typing

from ...types.click_event import ClickEvent
from ...types.lead_event import LeadEvent
from ...types.sale_event import SaleEvent

ListEventsResponse = typing.Union[typing.List[ClickEvent], typing.List[LeadEvent], typing.List[SaleEvent]]
