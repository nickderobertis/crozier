

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FlowApiV1SchemasUploadFileResponse(UniversalBaseModel):
    """
    Upload file response schema.
    """

    flow_id: typing_extensions.Annotated[str, FieldMetadata(alias="flowId"), pydantic.Field(alias="flowId")]
    file_path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
