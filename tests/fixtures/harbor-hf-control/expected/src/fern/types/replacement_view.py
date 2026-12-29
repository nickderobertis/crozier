

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .replacement_view_assembly import ReplacementViewAssembly
from .replacement_view_children_item import ReplacementViewChildrenItem
from .replacement_view_incurred import ReplacementViewIncurred
from .replacement_view_operator_selection import ReplacementViewOperatorSelection


class ReplacementView(UniversalBaseModel):
    run_id: str
    observed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last full projection observation; not an execution safety check.
    """

    operator_selection: typing.Optional[ReplacementViewOperatorSelection] = None
    children: typing.List[ReplacementViewChildrenItem]
    assembly: ReplacementViewAssembly
    incurred: typing.Optional[ReplacementViewIncurred] = None
    selected_cost_usd: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
