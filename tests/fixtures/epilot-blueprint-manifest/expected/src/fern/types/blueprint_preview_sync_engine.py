

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintPreviewSyncEngine(enum.StrEnum):
    """
    Engine that must install this preview, detected from the uploaded archive's own format (never from a feature flag or request parameter). `v3` is only reported for a correctly shaped and validly signed V3 package. Clients must install a `v3` preview through `POST /v3/blueprint-manifest/blueprint:install` and a `terraform` preview through `POST /v2/blueprint-manifest/blueprints:install`. Absent only on previews created before format detection shipped; treat an absent value as `terraform`.
    """

    TERRAFORM = "terraform"
    V3 = "v3"

    def visit(self, terraform: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintPreviewSyncEngine.TERRAFORM:
            return terraform()
        if self is BlueprintPreviewSyncEngine.V3:
            return v3()
