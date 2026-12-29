

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunRecordOperatorSelection(UniversalBaseModel):
    original_run_id: str
    trial_ids: typing.List[str]
    source_fingerprint: str = pydantic.Field()
    """
    Native source evidence fingerprint (sha256-prefixed), not the public budget-bound review hash.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
