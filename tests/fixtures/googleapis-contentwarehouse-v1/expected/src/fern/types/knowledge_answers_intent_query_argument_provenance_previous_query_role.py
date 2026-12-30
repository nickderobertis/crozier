

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryArgumentProvenancePreviousQueryRole(UniversalBaseModel):
    """
    The role that this data played in the previous query.
    """

    intent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="intentId"), pydantic.Field(alias="intentId")
    ] = None
    slot_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="slotName"), pydantic.Field(alias="slotName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
