

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .replacement_view_children_item_operator_selection import ReplacementViewChildrenItemOperatorSelection
from .replacement_view_children_item_status import ReplacementViewChildrenItemStatus


class ReplacementViewChildrenItem(UniversalBaseModel):
    run_id: str
    status: typing.Optional[ReplacementViewChildrenItemStatus] = None
    operator_selection: ReplacementViewChildrenItemOperatorSelection

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
