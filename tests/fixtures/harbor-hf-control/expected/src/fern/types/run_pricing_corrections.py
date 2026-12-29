

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_pricing_corrections_revisions_item import RunPricingCorrectionsRevisionsItem
from .run_pricing_corrections_schema_version import RunPricingCorrectionsSchemaVersion


class RunPricingCorrections(UniversalBaseModel):
    schema_version: RunPricingCorrectionsSchemaVersion
    run_id: str
    revisions: typing.List[RunPricingCorrectionsRevisionsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
