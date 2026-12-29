

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_data_column_column_name import SocialGraphApiDataColumnColumnName


class SocialGraphApiDataColumn(UniversalBaseModel):
    """
    LINT.IfChange
    """

    column_name: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiDataColumnColumnName],
        FieldMetadata(alias="columnName"),
        pydantic.Field(alias="columnName", description="The name of the column in CP2 for raw_contact_data."),
    ] = None
    """
    The name of the column in CP2 for raw_contact_data.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value of the data inside column.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
