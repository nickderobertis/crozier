

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...types.blueprint_job import BlueprintJob


class ListBlueprintJobsResponse(UniversalBaseModel):
    total: typing.Optional[int] = None
    results: typing.Optional[typing.List[BlueprintJob]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ListBlueprintJobsResponse)
