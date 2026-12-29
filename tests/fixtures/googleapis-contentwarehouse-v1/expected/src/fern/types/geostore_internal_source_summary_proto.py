

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_internal_source_summary_proto_provider import GeostoreInternalSourceSummaryProtoProvider


class GeostoreInternalSourceSummaryProto(UniversalBaseModel):
    dataset: typing.Optional[str] = pydantic.Field(default=None)
    """
    Within the above provider, the dataset from which this piece of data was generated. For fields that are auto-generated the "dataset" is likely to be some algorithm's or program's name. Similar to SourceInfoProto.dataset but with the difference that it is required to always be set. Providers that don't have a concept of dataset may use "default".
    """

    provider: typing.Optional[GeostoreInternalSourceSummaryProtoProvider] = pydantic.Field(default=None)
    """
    The data provider from which this piece of data was generated. Equivalent to SourceInfoProto.provider in the public schema.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
