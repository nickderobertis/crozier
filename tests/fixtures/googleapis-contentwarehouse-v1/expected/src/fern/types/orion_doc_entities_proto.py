

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OrionDocEntitiesProto(UniversalBaseModel):
    docid: typing.Optional[str] = None
    encoded_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="encodedEntity"),
        pydantic.Field(alias="encodedEntity", description="This is encoded using EntityCandidate::Encode"),
    ] = None
    """
    This is encoded using EntityCandidate::Encode
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
