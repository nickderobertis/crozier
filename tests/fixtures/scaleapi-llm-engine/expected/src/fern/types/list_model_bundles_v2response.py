

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_bundle_v2response import ModelBundleV2Response


class ListModelBundlesV2Response(UniversalBaseModel):
    """
    Response object for listing Model Bundles.
    """

    model_bundles: typing.List[ModelBundleV2Response]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
