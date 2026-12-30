

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryAttributeSignal(UniversalBaseModel):
    """
    Contains an attribute id and it's completion score.
    """

    attribute_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="attributeId"), pydantic.Field(alias="attributeId")
    ] = None
    score: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
