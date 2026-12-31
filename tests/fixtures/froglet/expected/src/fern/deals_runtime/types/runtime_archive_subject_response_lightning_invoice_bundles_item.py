

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.signed_artifact import SignedArtifact


class RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem(UniversalBaseModel):
    session_id: typing.Optional[str] = None
    bundle: typing.Optional[SignedArtifact] = None
    base_state: typing.Optional[str] = None
    success_state: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
