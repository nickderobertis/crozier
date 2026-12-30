

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .classifier_porn_site_data_versioned_score_site_rule_item import ClassifierPornSiteDataVersionedScoreSiteRuleItem


class ClassifierPornSiteDataVersionedScore(UniversalBaseModel):
    """
    The site porn score of the site to which the page of interest belongs to. Multiple versions are kept across large changes for some time. The Version-4 score is the average Universal Page Probability of all the site's pages, and will come with populated verticals4_score and site_rule (if any rule fires) fields. When using this score it is recommended to subscribe to the following mailing list: g/safesearch-announce.
    """

    score: typing.Optional[float] = None
    site_rule: typing_extensions.Annotated[
        typing.Optional[typing.List[ClassifierPornSiteDataVersionedScoreSiteRuleItem]],
        FieldMetadata(alias="siteRule"),
        pydantic.Field(alias="siteRule"),
    ] = None
    version: typing.Optional[int] = None
    verticals4score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="verticals4Score"),
        pydantic.Field(
            alias="verticals4Score",
            description="Please talk to safesearch@ before relying on any of these internal fields:",
        ),
    ] = None
    """
    Please talk to safesearch@ before relying on any of these internal fields:
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
