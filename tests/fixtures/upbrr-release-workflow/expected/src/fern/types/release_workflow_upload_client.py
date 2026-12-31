

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadClient(UniversalBaseModel):
    force_recheck: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="forceRecheck"), pydantic.Field(alias="forceRecheck")
    ] = None
    no_seed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noSeed"), pydantic.Field(alias="noSeed")
    ] = None
    qbit_category: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="qbitCategory"), pydantic.Field(alias="qbitCategory")
    ] = None
    qbit_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="qbitTag"), pydantic.Field(alias="qbitTag")
    ] = None
    selected: typing.Optional[str] = None
    skip_auto_discovery: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="skipAutoDiscovery"), pydantic.Field(alias="skipAutoDiscovery")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
