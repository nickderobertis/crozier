

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hook_provenance_hook_phase import HookProvenanceHookPhase


class HookProvenance(UniversalBaseModel):
    hook_phase: typing_extensions.Annotated[
        HookProvenanceHookPhase, FieldMetadata(alias="hookPhase"), pydantic.Field(alias="hookPhase")
    ]
    hook_iteration: typing_extensions.Annotated[
        int, FieldMetadata(alias="hookIteration"), pydantic.Field(alias="hookIteration")
    ]
    plugin_names: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="pluginNames"), pydantic.Field(alias="pluginNames")
    ]
    hook_i_ds: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="hookIDs"), pydantic.Field(alias="hookIDs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
