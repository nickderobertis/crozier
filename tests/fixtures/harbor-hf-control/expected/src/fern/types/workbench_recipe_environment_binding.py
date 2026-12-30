

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workbench_recipe_environment_binding_source import WorkbenchRecipeEnvironmentBindingSource


class WorkbenchRecipeEnvironmentBinding(UniversalBaseModel):
    name: str
    source: WorkbenchRecipeEnvironmentBindingSource
    value: typing.Optional[str] = None
    credential_ref: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
