

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_phrase import NlpSaftPhrase
from .nlp_saft_referent_explicitness import NlpSaftReferentExplicitness
from .nlp_saft_referent_role import NlpSaftReferentRole
from .nlp_saft_token import NlpSaftToken
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftReferent(UniversalBaseModel):
    """
    A referent contains information about what a discourse context entity is referring to. It acts like a canonical mention of the entity.
    """

    distance: typing.Optional[float] = pydantic.Field(default=None)
    """
    Distance of this referent from the markables in the Document. Smaller values imply that the referent is more accessible to be an antecedent for a markable in the Document. The expectation is that this field would increase with every new Document in which this referent is not mentioned.
    """

    explicitness: typing.Optional[NlpSaftReferentExplicitness] = None
    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this referent.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Entity name phrase. The phrase indices are relative to the token array above. The phrase should normally cover all the tokens in the name and the head must be set to be the head token of the name.
    """

    prominence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Prominence score for referent. This is roughly equivalent to the number of previous mentions of the referent.
    """

    role: typing.Optional[NlpSaftReferentRole] = None
    token: typing.Optional[typing.List[NlpSaftToken]] = pydantic.Field(default=None)
    """
    Tokenized representation for the canonical name of the referent entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
