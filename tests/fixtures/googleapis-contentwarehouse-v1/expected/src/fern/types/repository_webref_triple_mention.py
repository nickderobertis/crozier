

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_segment_mention import RepositoryWebrefSegmentMention


class RepositoryWebrefTripleMention(UniversalBaseModel):
    pred_mention: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSegmentMention],
        FieldMetadata(alias="predMention"),
        pydantic.Field(alias="predMention", description="Document mention of the predicate"),
    ] = None
    """
    Document mention of the predicate
    """

    scope_begin: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scopeBegin"),
        pydantic.Field(
            alias="scopeBegin",
            description="The [begin, end) byte offset of the document scope where this triple was annotated. This corresponds to a table row or a text sentence where the triple was identified. The sub_mention can be outside the scope when the subject is inferred from the table title.",
        ),
    ] = None
    """
    The [begin, end) byte offset of the document scope where this triple was annotated. This corresponds to a table row or a text sentence where the triple was identified. The sub_mention can be outside the scope when the subject is inferred from the table title.
    """

    scope_end: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="scopeEnd"), pydantic.Field(alias="scopeEnd")
    ] = None
    scope_fprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scopeFprint"),
        pydantic.Field(alias="scopeFprint", description="Fingerprint2011 of space-joined SAFT tokens in the scope."),
    ] = None
    """
    Fingerprint2011 of space-joined SAFT tokens in the scope.
    """

    stuff: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Generic container to hold additional data such as triple scoped signals. Data that can be stored in this field and their TypeIds: repository_webref::universal::webit::ScopeSignals (TypeId 192754198), defined in repository/webref/universal/processors/understanding/webit.proto
    """

    sub_mention: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSegmentMention],
        FieldMetadata(alias="subMention"),
        pydantic.Field(alias="subMention", description="Document mention of the subject"),
    ] = None
    """
    Document mention of the subject
    """

    value_mention: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSegmentMention],
        FieldMetadata(alias="valueMention"),
        pydantic.Field(alias="valueMention", description="Document mention of the value"),
    ] = None
    """
    Document mention of the value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
