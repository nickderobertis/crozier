

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .origin import Origin


class TailoredBullet(UniversalBaseModel):
    bullet_id: typing_extensions.Annotated[str, FieldMetadata(alias="bulletId"), pydantic.Field(alias="bulletId")]
    needs_signoff: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="needsSignoff"), pydantic.Field(alias="needsSignoff")
    ] = None
    origin: Origin
    source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")
    ] = None
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
