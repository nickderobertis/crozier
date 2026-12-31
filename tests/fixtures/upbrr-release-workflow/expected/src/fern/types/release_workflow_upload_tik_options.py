

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadTikOptions(UniversalBaseModel):
    asian: typing.Optional[bool] = None
    disc_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discType"), pydantic.Field(alias="discType")
    ] = None
    foreign: typing.Optional[bool] = None
    opera: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
