

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_identifier import KnowledgeAnswersIntentQueryIdentifier


class KnowledgeAnswersIntentQuerySimpleValue(UniversalBaseModel):
    """
    A message representing a simple literal value.
    """

    bool_value: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="boolValue"), pydantic.Field(alias="boolValue")
    ] = None
    double_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="doubleValue"), pydantic.Field(alias="doubleValue")
    ] = None
    identifier: typing.Optional[KnowledgeAnswersIntentQueryIdentifier] = None
    int_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="intValue"), pydantic.Field(alias="intValue")
    ] = None
    string_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stringValue"), pydantic.Field(alias="stringValue")
    ] = None
    ungrounded_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ungroundedValue"),
        pydantic.Field(
            alias="ungroundedValue",
            description='Ungrounded value contains the part of the query (or web snippet, etc.) that was not understood. For more information on this field, see the "Ungrounded value" item in the table of contents of go/iql-v1',
        ),
    ] = None
    """
    Ungrounded value contains the part of the query (or web snippet, etc.) that was not understood. For more information on this field, see the "Ungrounded value" item in the table of contents of go/iql-v1
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
