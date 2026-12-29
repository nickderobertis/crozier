

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VersionInfo(UniversalBaseModel):
    """
    Information about the software.
    """

    version: str
    built_at_millis: typing_extensions.Annotated[
        int, FieldMetadata(alias="builtAtMillis"), pydantic.Field(alias="builtAtMillis")
    ]
    built_at_string: typing_extensions.Annotated[
        str, FieldMetadata(alias="builtAtString"), pydantic.Field(alias="builtAtString")
    ]
    git_commit: typing_extensions.Annotated[str, FieldMetadata(alias="gitCommit"), pydantic.Field(alias="gitCommit")]
    git_version: typing_extensions.Annotated[str, FieldMetadata(alias="gitVersion"), pydantic.Field(alias="gitVersion")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
