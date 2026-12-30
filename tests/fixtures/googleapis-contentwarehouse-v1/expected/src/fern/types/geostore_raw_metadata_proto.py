

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_raw_metadata_proto_conflation_method import GeostoreRawMetadataProtoConflationMethod


class GeostoreRawMetadataProto(UniversalBaseModel):
    conflation_method: typing_extensions.Annotated[
        typing.Optional[GeostoreRawMetadataProtoConflationMethod],
        FieldMetadata(alias="conflationMethod"),
        pydantic.Field(
            alias="conflationMethod",
            description="Method to use when conflating together RawDataProto values at the same key NB: If you add a new ConflationMethod, then you must add the corresponding logic to MergeRawData to conflate the RawDataProto values using this method.",
        ),
    ] = None
    """
    Method to use when conflating together RawDataProto values at the same key NB: If you add a new ConflationMethod, then you must add the corresponding logic to MergeRawData to conflate the RawDataProto values using this method.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Self-contained documentation about what this field represents and how its values are encoded.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The key being described.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A longer, human-readable name associated with this key. The label might be used in a data explorer tool, for example.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
