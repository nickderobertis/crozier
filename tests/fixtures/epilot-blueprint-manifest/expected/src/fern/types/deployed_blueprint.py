

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_resource import BlueprintResource
from .common_blueprint_fields import CommonBlueprintFields
from .deployed_blueprint_source_type import DeployedBlueprintSourceType


class DeployedBlueprint(CommonBlueprintFields):
    source_type: DeployedBlueprintSourceType
    resources: typing.Optional[typing.List[BlueprintResource]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
