

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_id import TrackerId


class ReleaseWorkflowUploadApproval(UniversalBaseModel):
    confirmed: bool
    tracker_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
