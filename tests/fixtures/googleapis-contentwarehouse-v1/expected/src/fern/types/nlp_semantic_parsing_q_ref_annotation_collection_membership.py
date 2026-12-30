

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingQRefAnnotationCollectionMembership(UniversalBaseModel):
    collection_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="collectionId"),
        pydantic.Field(
            alias="collectionId",
            description='Identifier of the collection. Usually something like "/collection/us_states".',
        ),
    ] = None
    """
    Identifier of the collection. Usually something like "/collection/us_states".
    """

    collection_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="collectionScore"),
        pydantic.Field(
            alias="collectionScore",
            description="A value in [0, 1] indicating the relevance of the collection given this entity. NOTE: This field is deprecated and will stop being populated soon. In the meantime, it will always be populated with 1.0.",
        ),
    ] = None
    """
    A value in [0, 1] indicating the relevance of the collection given this entity. NOTE: This field is deprecated and will stop being populated soon. In the meantime, it will always be populated with 1.0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
