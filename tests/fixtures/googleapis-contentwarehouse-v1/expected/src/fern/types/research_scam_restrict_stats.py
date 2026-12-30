

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScamRestrictStats(UniversalBaseModel):
    """
    Structure to hold the number of active and total datapoints for a given dataset, as defined below. Last used: 2
    """

    num_active_datapoints: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numActiveDatapoints"),
        pydantic.Field(
            alias="numActiveDatapoints",
            description="The number of datapoints that are whitelisted by restricts specified for this query, across all shards for which the query executed successfully. In other words, this represents the number of datapoints that could potentially be returned if they were close enough to the query according to the selected distance measure. If restricts are disabled, this will be equal to num_total_datapoints.",
        ),
    ] = None
    """
    The number of datapoints that are whitelisted by restricts specified for this query, across all shards for which the query executed successfully. In other words, this represents the number of datapoints that could potentially be returned if they were close enough to the query according to the selected distance measure. If restricts are disabled, this will be equal to num_total_datapoints.
    """

    num_total_datapoints: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numTotalDatapoints"),
        pydantic.Field(
            alias="numTotalDatapoints",
            description="The number of total datapoints in all shards of this dataset for which the query executed successfully. This is returned for convenience so that a ratio can be easily computed, and so that num_active_datapoints can be put in perspective for partially successful queries, i.e. queries where only some shards were successful.",
        ),
    ] = None
    """
    The number of total datapoints in all shards of this dataset for which the query executed successfully. This is returned for convenience so that a ratio can be easily computed, and so that num_active_datapoints can be put in perspective for partially successful queries, i.e. queries where only some shards were successful.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
