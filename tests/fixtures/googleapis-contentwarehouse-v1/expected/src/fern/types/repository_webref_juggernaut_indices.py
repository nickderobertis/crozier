

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_juggernaut_indices_type import RepositoryWebrefJuggernautIndicesType


class RepositoryWebrefJuggernautIndices(UniversalBaseModel):
    """
    Identifies the source of Spore segments in the CompositeDoc.
    """

    index: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Index within the proto. Several indices are necessary in case of nested repeated fields. The data can be accessed as follows: TOPICS: topic_annotations.kg_schema_topic(index(0)) .property_value(index(1)) .value(index(2)); TRIPLES: reconcile_request.triple(index(0));
    """

    type: typing.Optional[RepositoryWebrefJuggernautIndicesType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
