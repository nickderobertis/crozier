

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_resource_id import PublicResourceId


class WorkflowMediaSelection(UniversalBaseModel):
    artifact_ids: typing_extensions.Annotated[
        typing.List[PublicResourceId], FieldMetadata(alias="artifactIds"), pydantic.Field(alias="artifactIds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
