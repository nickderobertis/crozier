

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_resource_id import BlueprintResourceId
from .resource_node_type import ResourceNodeType
from .skipped_blueprint_resource_reason import SkippedBlueprintResourceReason


class SkippedBlueprintResource(UniversalBaseModel):
    """
    A resource that was requested (or discovered as a dependency) but was not
    added to the Blueprint. Reasons are stable machine-readable codes.
    """

    id: BlueprintResourceId
    type: ResourceNodeType
    reason: SkippedBlueprintResourceReason

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
