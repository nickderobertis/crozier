

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncPartnerV1(UniversalBaseModel):
    in_timeline: typing_extensions.Annotated[
        bool, FieldMetadata(alias="inTimeline"), pydantic.Field(alias="inTimeline", description="In timeline")
    ]
    """
    In timeline
    """

    shared_by_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="sharedById"), pydantic.Field(alias="sharedById", description="Shared by ID")
    ]
    """
    Shared by ID
    """

    shared_with_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="sharedWithId"), pydantic.Field(alias="sharedWithId", description="Shared with ID")
    ]
    """
    Shared with ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
