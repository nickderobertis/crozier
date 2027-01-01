

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class GetActivityResponse(UniversalBaseModel):
    data: typing.Optional["Activity"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.activity import Activity
from ...types.activity_revisions_item import ActivityRevisionsItem
from ...types.revisions import Revisions
from ...types.revisions_activity import RevisionsActivity

update_forward_refs(
    GetActivityResponse,
    Activity=Activity,
    ActivityRevisionsItem=ActivityRevisionsItem,
    Revisions=Revisions,
    RevisionsActivity=RevisionsActivity,
)
