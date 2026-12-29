

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generated_blob_parameters_used import GeneratedBlobParametersUsed


class GeneratedBlob(UniversalBaseModel):
    blob_url: str
    parameters_used: GeneratedBlobParametersUsed

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
