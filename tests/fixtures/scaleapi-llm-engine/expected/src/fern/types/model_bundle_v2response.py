

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_bundle_v2response_flavor import ModelBundleV2ResponseFlavor


class ModelBundleV2Response(UniversalBaseModel):
    """
    Response object for a single Model Bundle.
    """

    id: str
    name: str
    metadata: typing.Dict[str, typing.Any]
    created_at: dt.datetime
    model_artifact_ids: typing.List[str]
    schema_location: typing.Optional[str] = None
    flavor: ModelBundleV2ResponseFlavor

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
