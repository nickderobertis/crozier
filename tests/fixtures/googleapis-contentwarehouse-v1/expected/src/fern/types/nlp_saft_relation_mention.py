

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_phrase import NlpSaftPhrase
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftRelationMention(UniversalBaseModel):
    """
    Mentions of relations in the document. A relation mention is between a mention of the source entity and a mention of the target entity.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this relation mention.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Phrase in the document that indicates the relation mention.
    """

    source: typing.Optional[int] = pydantic.Field(default=None)
    """
    Source and target mention indices. These are indices into the mention arrays for their respective entities. The target is not used for attributes.
    """

    source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="sourceInfo"),
        pydantic.Field(
            alias="sourceInfo", description="The info of the source models or systems of the relation mention."
        ),
    ] = None
    """
    The info of the source models or systems of the relation mention.
    """

    target: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
