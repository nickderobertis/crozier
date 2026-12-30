

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalHyperReliableDataGcidSynsOverride(UniversalBaseModel):
    """
    Set only when hyper_reliable is true. These are gcids and scores for hyper-reliable categories in ariane/182060. These are overridden for a few hyper-reliable categories, and may not be present everywhere.
    """

    gcid_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="gcidScore"), pydantic.Field(alias="gcidScore")
    ] = None
    hyper_reliable_gcid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hyperReliableGcid"), pydantic.Field(alias="hyperReliableGcid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
