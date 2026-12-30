

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mention_component import RepositoryWebrefMentionComponent


class RepositoryWebrefMentionCompoundMention(UniversalBaseModel):
    """
    A single compound mention. Next available tag: 3
    """

    component: typing.Optional[typing.List[RepositoryWebrefMentionComponent]] = pydantic.Field(default=None)
    """
    References to the component mentions which the MRF needs to be fully expanded. It is guaranteed that for a given set of components there exists only a single CompoundMention, i.e. the CompoundMentions are deduped to be unique so each set of components is present only once. The ArgumentValue of the WebrefEntity.mrf refer to these components via ComponentReference; it is guaranteed there are as many components as the MRF expression refers to.
    """

    mrf_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="mrfIndex"),
        pydantic.Field(
            alias="mrfIndex",
            description="The WebrefEntity.mrf indices which this compound applies to. There can be at most one CompoundMention which claims an MRF index, but it is possible there are MRF expressions which are not claimed by any CompoundMention.",
        ),
    ] = None
    """
    The WebrefEntity.mrf indices which this compound applies to. There can be at most one CompoundMention which claims an MRF index, but it is possible there are MRF expressions which are not claimed by any CompoundMention.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
