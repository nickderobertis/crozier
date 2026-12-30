

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_personalization_knex_annotation_item_topic import SocialPersonalizationKnexAnnotationItemTopic


class SocialPersonalizationKnexAnnotationItem(UniversalBaseModel):
    """
    Next Tag: 8
    """

    confidence: typing.Optional[float] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the item for debugging. Note that this field is populated only in a few select places.
    """

    equivalent_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="equivalentMid"),
        pydantic.Field(
            alias="equivalentMid",
            description="If this field exists, then there exists a commonly used MID (typically a public MID, i.e., one in /m/) that approximates the meaning for this particular k'nex topic. For example, the value of this field for k'nex topic Tennis (/t/236) is /m/07bs0. The difference between k'nex /m/07bs0 and webref /m/07bs0 is as follows. If a content is annotated with webref /m/07bs0, then the content has to explicitly mention \"Tennis\" in some way, whereas if a content is annotated with k'nex /m/07bs0, then the content simply needs to talk about stuff related to tennis. Note that this field is not populated for all queries. For example, the compound concept \"Tennis in California\" does not have an associated mid. This field is intended to help external clients transit to k'nex.",
        ),
    ] = None
    """
    If this field exists, then there exists a commonly used MID (typically a public MID, i.e., one in /m/) that approximates the meaning for this particular k'nex topic. For example, the value of this field for k'nex topic Tennis (/t/236) is /m/07bs0. The difference between k'nex /m/07bs0 and webref /m/07bs0 is as follows. If a content is annotated with webref /m/07bs0, then the content has to explicitly mention "Tennis" in some way, whereas if a content is annotated with k'nex /m/07bs0, then the content simply needs to talk about stuff related to tennis. Note that this field is not populated for all queries. For example, the compound concept "Tennis in California" does not have an associated mid. This field is intended to help external clients transit to k'nex.
    """

    generality: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score that measures how broad / narrow a topic is, independent of the document and/or user profile. This is an experimental score and is not populated by default. Currently, it is in the range of [0, 1], where the higher the score is, the more general a topic is. Please talk to sherlock-dev@ before using this score. Populated when debug_level > 0.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    This is an MID in the /t/ namespace. We will migrate them to /g/ in Q3'15.
    """

    related_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialPersonalizationKnexAnnotationItemTopic]],
        FieldMetadata(alias="relatedEntity"),
        pydantic.Field(alias="relatedEntity"),
    ] = None
    topicality: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
