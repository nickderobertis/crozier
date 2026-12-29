

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tailored_bullet import TailoredBullet


class TailoredItem(UniversalBaseModel):
    company: typing.Optional[str] = None
    highlights: typing.Optional[typing.List[TailoredBullet]] = None
    item_id: typing_extensions.Annotated[str, FieldMetadata(alias="itemId"), pydantic.Field(alias="itemId")]
    position: typing.Optional[str] = None
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
