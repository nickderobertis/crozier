

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_generic_feature_vector import ResearchScamGenericFeatureVector


class NlpSciencelitRetrievalQueryEncodingDebugInfo(UniversalBaseModel):
    scam_query_encoding: typing_extensions.Annotated[
        typing.Optional[ResearchScamGenericFeatureVector],
        FieldMetadata(alias="scamQueryEncoding"),
        pydantic.Field(alias="scamQueryEncoding", description="The query encoding sent to scam for retrieval."),
    ] = None
    """
    The query encoding sent to scam for retrieval.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
