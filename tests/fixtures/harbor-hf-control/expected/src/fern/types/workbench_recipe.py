

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workbench_recipe_environment_binding import WorkbenchRecipeEnvironmentBinding
from .workbench_recipe_output_declaration import WorkbenchRecipeOutputDeclaration
from .workbench_recipe_route_api import WorkbenchRecipeRouteApi
from .workbench_recipe_schema_version import WorkbenchRecipeSchemaVersion


class WorkbenchRecipe(UniversalBaseModel):
    schema_version: WorkbenchRecipeSchemaVersion
    name: str
    setup_command: str
    run_command: str
    route_api: WorkbenchRecipeRouteApi
    setup_timeout_seconds: int
    environment: typing.List[WorkbenchRecipeEnvironmentBinding]
    outputs: WorkbenchRecipeOutputDeclaration

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
