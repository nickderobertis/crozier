

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .roadmap_feature_detail_interactions_item_user import RoadmapFeatureDetailInteractionsItemUser


class RoadmapFeatureDetailInteractionsItem(UniversalBaseModel):
    type: typing.Optional[str] = None
    value: typing.Optional[int] = None
    comment: typing.Optional[str] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    user: typing.Optional[RoadmapFeatureDetailInteractionsItemUser] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
