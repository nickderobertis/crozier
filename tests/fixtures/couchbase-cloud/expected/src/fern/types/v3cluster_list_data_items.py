

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class V3ClusterListDataItems(UniversalBaseModel):
    environment: str
    cloud_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cloudId"), pydantic.Field(alias="cloudId")
    ] = None
    id: str
    name: str
    project_id: typing_extensions.Annotated[str, FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
