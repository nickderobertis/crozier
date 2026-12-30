

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreFeatureHistoryMetadataProto(UniversalBaseModel):
    """
    Metadata related to the history of a given feature in the Geo repository.
    """

    feature_birth_timestamp_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureBirthTimestampUs"),
        pydantic.Field(
            alias="featureBirthTimestampUs",
            description="The timestamp (in microseconds since the UNIX epoch) when this feature first went live in the Geo repository. Note that this has no relation to the birth data of that geographical entity in the real world.",
        ),
    ] = None
    """
    The timestamp (in microseconds since the UNIX epoch) when this feature first went live in the Geo repository. Note that this has no relation to the birth data of that geographical entity in the real world.
    """

    last_modification_timestamp_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModificationTimestampUs"),
        pydantic.Field(
            alias="lastModificationTimestampUs",
            description="The timestamp (in microseconds since the UNIX epoch) of the last modification to the feature. Note this includes attachment modifications. The feature's initial creation is also considered as a modification. This is useful for those that consume features via both listening to notifications and reading from repository snapshots. This timestamp can be used to decide whether a feature in the snapshot was already seen in a more recent state through the notifications.",
        ),
    ] = None
    """
    The timestamp (in microseconds since the UNIX epoch) of the last modification to the feature. Note this includes attachment modifications. The feature's initial creation is also considered as a modification. This is useful for those that consume features via both listening to notifications and reading from repository snapshots. This timestamp can be used to decide whether a feature in the snapshot was already seen in a more recent state through the notifications.
    """

    removal_timestamp_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="removalTimestampUs"),
        pydantic.Field(
            alias="removalTimestampUs",
            description="The timestamp (in microseconds since the UNIX epoch) of the deletion time of the feature. If the feature is currently removed, this field gets populated with the timestamp the feature first became removed after being live (or being removed from beginning). This field won't be set if the feature is live.",
        ),
    ] = None
    """
    The timestamp (in microseconds since the UNIX epoch) of the deletion time of the feature. If the feature is currently removed, this field gets populated with the timestamp the feature first became removed after being live (or being removed from beginning). This field won't be set if the feature is live.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
