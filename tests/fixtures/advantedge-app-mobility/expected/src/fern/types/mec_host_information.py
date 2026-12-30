

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_value_pairs import KeyValuePairs


class MecHostInformation(UniversalBaseModel):
    host_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hostName"),
        pydantic.Field(alias="hostName", description="Human-readable name of MEC host."),
    ] = None
    """
    Human-readable name of MEC host.
    """

    host_id: typing_extensions.Annotated[
        KeyValuePairs,
        FieldMetadata(alias="hostId"),
        pydantic.Field(
            alias="hostId",
            description="'This data type represents a list of key-value pairs. The order of the pairs in the list is not significant. In JSON, a set of key-value pairs is represented as an object. It shall comply with the provisions defined in clause 4 of IETF RFC 8259'",
        ),
    ]
    """
    'This data type represents a list of key-value pairs. The order of the pairs in the list is not significant. In JSON, a set of key-value pairs is represented as an object. It shall comply with the provisions defined in clause 4 of IETF RFC 8259'
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
