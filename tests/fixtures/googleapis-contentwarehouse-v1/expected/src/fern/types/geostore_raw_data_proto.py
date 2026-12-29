

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreRawDataProto(UniversalBaseModel):
    """
    A RawDataProto is a key-value pair that represents arbitrary source data from a particular provider. Raw data can be attached to features using their source_info field.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The key associated with this data item. For source data in shape file format, this will typically be a column name. Keys need to be unique with respect to a particular data source (see DataSourceProto), but they do not need to be globally unique. You can look up the documentation for a key (e.g. a longer label and description) by following the source_id link of the parent SourceInfoProto, which takes you to a TYPE_DATA_SOURCE feature, and then looking up the corresponding RawMetadataProto object for this key in that feature's optional data_source field.
    """

    value_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="valueString"),
        pydantic.Field(
            alias="valueString",
            description="All data items are represented as strings, the logic being that it is easy to convert other data types to strings, and there is no need to access this data efficiently.",
        ),
    ] = None
    """
    All data items are represented as strings, the logic being that it is easy to convert other data types to strings, and there is no need to access this data efficiently.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
