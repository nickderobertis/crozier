

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefEntityScores(UniversalBaseModel):
    """
    Keeps a set of scores about an entity. Next available tag: 20.
    """

    alpha_entity_idf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="alphaEntityIdf"),
        pydantic.Field(
            alias="alphaEntityIdf",
            description="This field is only for debugging and link weight experiments. It stores the entity's idf from the alpha model. Alpha idfs are used for link weight computations and available during model omega building via enricher_current_entity_idf_for_link_direction.",
        ),
    ] = None
    """
    This field is only for debugging and link weight experiments. It stores the entity's idf from the alpha model. Alpha idfs are used for link weight computations and available during model omega building via enricher_current_entity_idf_for_link_direction.
    """

    common_ngram_prob: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commonNgramProb"),
        pydantic.Field(
            alias="commonNgramProb", description="Probability that the entity is a common ngram (e.g. from dictionary)."
        ),
    ] = None
    """
    Probability that the entity is a common ngram (e.g. from dictionary).
    """

    entity_idf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="entityIdf"),
        pydantic.Field(
            alias="entityIdf",
            description="The final (model omega) idf of an entity. Equals log2(1 / probability of the entity to appear in a document). This probability is currently estimated from its names (i.e. it is a sum of the name frequency weighted by P(entity | name)).",
        ),
    ] = None
    """
    The final (model omega) idf of an entity. Equals log2(1 / probability of the entity to appear in a document). This probability is currently estimated from its names (i.e. it is a sum of the name frequency weighted by P(entity | name)).
    """

    name_capitalization_prob: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nameCapitalizationProb"),
        pydantic.Field(
            alias="nameCapitalizationProb",
            description="The following field is deprecated and should eventually be removed. It uses data and rules that have not been refreshed for ~10y and KG has changed a lot in the meantime. ",
        ),
    ] = None
    """
    The following field is deprecated and should eventually be removed. It uses data and rules that have not been refreshed for ~10y and KG has changed a lot in the meantime. 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
