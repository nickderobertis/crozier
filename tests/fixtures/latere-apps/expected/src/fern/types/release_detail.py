

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deploy import Deploy
from .release import Release


class ReleaseDetail(UniversalBaseModel):
    """
    A release with the deploys it names. Each deploy is absent until the release has it.
    """

    deploy: typing.Optional[Deploy] = None
    release: Release
    source_deploy: typing.Optional[Deploy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
