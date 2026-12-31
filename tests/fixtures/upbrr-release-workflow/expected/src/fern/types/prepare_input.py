

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_search_policy import ClientSearchPolicy
from .external_freshness import ExternalFreshness
from .preparation_controls import PreparationControls
from .preparation_intent import PreparationIntent
from .preparation_policy import PreparationPolicy
from .release_fact_instructions import ReleaseFactInstructions


class PrepareInput(UniversalBaseModel):
    controls: typing_extensions.Annotated[
        PreparationControls, FieldMetadata(alias="Controls"), pydantic.Field(alias="Controls")
    ]
    external_freshness: typing_extensions.Annotated[
        ExternalFreshness, FieldMetadata(alias="ExternalFreshness"), pydantic.Field(alias="ExternalFreshness")
    ]
    force: typing_extensions.Annotated[bool, FieldMetadata(alias="Force"), pydantic.Field(alias="Force")]
    instructions: typing_extensions.Annotated[
        ReleaseFactInstructions, FieldMetadata(alias="Instructions"), pydantic.Field(alias="Instructions")
    ]
    intent: typing_extensions.Annotated[
        PreparationIntent, FieldMetadata(alias="Intent"), pydantic.Field(alias="Intent")
    ]
    policy: typing_extensions.Annotated[
        PreparationPolicy, FieldMetadata(alias="Policy"), pydantic.Field(alias="Policy")
    ]
    require_prepared: typing_extensions.Annotated[
        bool, FieldMetadata(alias="RequirePrepared"), pydantic.Field(alias="RequirePrepared")
    ]
    search: typing_extensions.Annotated[
        ClientSearchPolicy, FieldMetadata(alias="Search"), pydantic.Field(alias="Search")
    ]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
