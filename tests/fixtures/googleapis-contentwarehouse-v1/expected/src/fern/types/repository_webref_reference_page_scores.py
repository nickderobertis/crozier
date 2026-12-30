

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefReferencePageScores(UniversalBaseModel):
    """
    Signals used for mining new reference pages, set by the reference-page-scorer processor.
    """

    book_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bookScore"),
        pydantic.Field(
            alias="bookScore",
            description="Stores score for later offline voting to choose reference pages. If zero, it's not a good book reference page.",
        ),
    ] = None
    """
    Stores score for later offline voting to choose reference pages. If zero, it's not a good book reference page.
    """

    reference_page_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referencePageScore"),
        pydantic.Field(
            alias="referencePageScore", description="Reference page score used to select the reference page owner."
        ),
    ] = None
    """
    Reference page score used to select the reference page owner.
    """

    selected: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if the entity is selected as the reference page owner.
    """

    single_topicness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="singleTopicness"),
        pydantic.Field(
            alias="singleTopicness", description="A score in [0, 1] which indicates the single topicness of the entity."
        ),
    ] = None
    """
    A score in [0, 1] which indicates the single topicness of the entity.
    """

    single_topicness_v2: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="singleTopicnessV2"),
        pydantic.Field(
            alias="singleTopicnessV2",
            description="This should have the same semantic as single_topicness, and should replace it in the long term.",
        ),
    ] = None
    """
    This should have the same semantic as single_topicness, and should replace it in the long term.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
