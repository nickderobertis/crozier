

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .app_blueprint_source_type import AppBlueprintSourceType
from .blueprint_resource import BlueprintResource
from .common_blueprint_fields import CommonBlueprintFields


class AppBlueprint(CommonBlueprintFields):
    source_type: AppBlueprintSourceType
    resources: typing.Optional[typing.List[BlueprintResource]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
