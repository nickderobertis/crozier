

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadPlaylistSelection(UniversalBaseModel):
    selected: typing.List[str]
    use_all: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="useAll"), pydantic.Field(alias="useAll")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
