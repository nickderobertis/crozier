

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_meaning_schema_slot_key import KnowledgeAnswersMeaningSchemaSlotKey


class KnowledgeAnswersMarkerOpenQuestion(UniversalBaseModel):
    """
    Indicates a question, requesting the value of a specified slot. Not applicable if the requested slot simultaneously appears as an argument. See go/requested-slots for details. Next ID: 3
    """

    slot_key: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersMeaningSchemaSlotKey],
        FieldMetadata(alias="slotKey"),
        pydantic.Field(
            alias="slotKey",
            description="Note: This is still under development and not available for general use. Contact meaning-platform-eng@ for questions.",
        ),
    ] = None
    """
    Note: This is still under development and not available for general use. Contact meaning-platform-eng@ for questions.
    """

    slot_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="slotName"),
        pydantic.Field(
            alias="slotName",
            description="One or multiple slots may be requested by the marker. See go/mrf-multiple-output-slots for details on requesting multiple output slots.",
        ),
    ] = None
    """
    One or multiple slots may be requested by the marker. See go/mrf-multiple-output-slots for details on requesting multiple output slots.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
