

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_provenance_proto_provider import GeostoreProvenanceProtoProvider


class GeostoreProvenanceProto(UniversalBaseModel):
    """
    This is a minimal version of SourceInfoProto.
    """

    dataset: typing.Optional[str] = pydantic.Field(default=None)
    """
    The dataset from which this the referenced data was created. The content of this string will be determined by the data provider, and may encode extra information, such as data confidence.
    """

    provider: typing.Optional[GeostoreProvenanceProtoProvider] = pydantic.Field(default=None)
    """
    The data provider from which the referenced data was generated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
