

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Workspace(UniversalBaseModel):
    id: str
    type: str
    name: str
    branch: typing.Optional[str] = None
    directory: typing.Optional[str] = None
    extra: typing.Optional[typing.Any] = None
    project_id: typing_extensions.Annotated[str, FieldMetadata(alias="projectID"), pydantic.Field(alias="projectID")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
