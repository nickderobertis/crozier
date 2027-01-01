

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .build_info_channel import BuildInfoChannel
from .build_info_deployment import BuildInfoDeployment


class BuildInfo(UniversalBaseModel):
    version: str
    channel: BuildInfoChannel
    commit: typing.Optional[str] = None
    built_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="builtAt"), pydantic.Field(alias="builtAt")
    ] = None
    deployment: BuildInfoDeployment

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
