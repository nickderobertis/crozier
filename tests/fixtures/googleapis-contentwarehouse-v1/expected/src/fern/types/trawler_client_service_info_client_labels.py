

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_client_service_info_client_labels_client_label_values import (
    TrawlerClientServiceInfoClientLabelsClientLabelValues,
)


class TrawlerClientServiceInfoClientLabels(UniversalBaseModel):
    """
    ClientLabels contains client-specified key/value pairs, used to annotate individual FetchRequests and FetchReplies. This is primarily useful when the Multiverse Nexus performs postprocessing of fetchreplies. ClientLabels essentially allow clients to use the Nexus UI to slice statistics computed on fetchreplies by the specified key/value pairs. Note: we don't use "map" type here delibrately in order to avoid the non-deterministric serialization of the "map" field. See b/69064361 for more details.
    """

    labels_deprecated: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, TrawlerClientServiceInfoClientLabelsClientLabelValues]],
        FieldMetadata(alias="labelsDeprecated"),
        pydantic.Field(
            alias="labelsDeprecated",
            description="======================== End of Deprecated Part ========================",
        ),
    ] = None
    """
    ======================== End of Deprecated Part ========================
    """

    name: typing.Optional[str] = None
    values: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
