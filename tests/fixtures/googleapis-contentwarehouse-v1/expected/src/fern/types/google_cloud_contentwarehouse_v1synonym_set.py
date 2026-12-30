

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1synonym_set_synonym import GoogleCloudContentwarehouseV1SynonymSetSynonym


class GoogleCloudContentwarehouseV1SynonymSet(UniversalBaseModel):
    """
    Represents a list of synonyms for a given context. For example a context "sales" could contain: Synonym 1: sale, invoice, bill, order Synonym 2: money, credit, finance, payment Synonym 3: shipping, freight, transport Each SynonymSets should be disjoint
    """

    context: typing.Optional[str] = pydantic.Field(default=None)
    """
    This is a freeform field. Example contexts can be "sales," "engineering," "real estate," "accounting," etc. The context can be supplied during search requests.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the SynonymSet This is mandatory for google.api.resource. Format: projects/{project_number}/locations/{location}/synonymSets/{context}.
    """

    synonyms: typing.Optional[typing.List[GoogleCloudContentwarehouseV1SynonymSetSynonym]] = pydantic.Field(
        default=None
    )
    """
    List of Synonyms for the context.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
