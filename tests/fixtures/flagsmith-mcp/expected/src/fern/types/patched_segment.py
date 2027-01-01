

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata import Metadata
from .segment_rule import SegmentRule


class PatchedSegment(UniversalBaseModel):
    """
    Functionality for serializers that need to handle metadata
    """

    id: typing.Optional[int] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    project: typing.Optional[int] = None
    feature: typing.Optional[int] = None
    version_of: typing.Optional[int] = None
    rules: typing.Optional[typing.List[SegmentRule]] = None
    metadata: typing.Optional[typing.List[Metadata]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
