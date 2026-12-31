

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspaceMobileModuleFlagsResponse(UniversalBaseModel):
    hidden_module_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="hiddenModuleIds"),
        pydantic.Field(
            alias="hiddenModuleIds", description="Sorted legacy list of mobile module IDs hidden for this workspace."
        ),
    ]
    """
    Sorted legacy list of mobile module IDs hidden for this workspace.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
