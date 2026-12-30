

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryMuninSignals(UniversalBaseModel):
    """
    Signals derived from Munin Function call annotations.
    """

    is_isolated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIsolated"),
        pydantic.Field(
            alias="isIsolated",
            description="If the modifier is only a good soft modifier by itself, then we would trigger only if it's the only modifier",
        ),
    ] = None
    """
    If the modifier is only a good soft modifier by itself, then we would trigger only if it's the only modifier
    """

    soft_modifier_collection: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="softModifierCollection"),
        pydantic.Field(
            alias="softModifierCollection",
            description="Signals for $ListQueryRuleWithSoftModifier. Collections allowed by the soft modifier.",
        ),
    ] = None
    """
    Signals for $ListQueryRuleWithSoftModifier. Collections allowed by the soft modifier.
    """

    text_is_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="textIsGenerated"),
        pydantic.Field(
            alias="textIsGenerated",
            description="If true, the text for this argument did not come from the query, but was generated somehow else.",
        ),
    ] = None
    """
    If true, the text for this argument did not come from the query, but was generated somehow else.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
