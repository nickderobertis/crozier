

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_manual_reviewer_info_credential_item import AbuseiamManualReviewerInfoCredentialItem


class AbuseiamManualReviewerInfo(UniversalBaseModel):
    credential: typing.Optional[typing.List[AbuseiamManualReviewerInfoCredentialItem]] = None
    username: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
