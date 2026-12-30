

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackendType(enum.StrEnum):
    """
    Attributes:
        AMDDEVCLOUD (BackendType): AMD Developer Cloud
        AWS (BackendType): Amazon Web Services
        AZURE (BackendType): Microsoft Azure
        CLOUDRIFT (BackendType): CloudRift
        CRUSOE (BackendType): Crusoe
        CUDO (BackendType): Cudo
        DATACRUNCH (BackendType): DataCrunch (for backward compatibility)
        DIGITALOCEAN (BackendType): DigitalOcean
        DSTACK (BackendType): dstack Sky
        GCP (BackendType): Google Cloud Platform
        HOTAISLE (BackendType): Hot Aisle
        JARVISLABS (BackendType): JarvisLabs
        KUBERNETES (BackendType): Kubernetes
        LAMBDA (BackendType): Lambda Cloud
        NEBIUS (BackendType): Nebius AI Cloud
        OCI (BackendType): Oracle Cloud Infrastructure
        RUNPOD (BackendType): Runpod Cloud
        TENSORDOCK (BackendType): TensorDock Marketplace
        VASTAI (BackendType): Vast.ai Marketplace
        VERDA (BackendType): Verda Cloud
        VULTR (BackendType): Vultr
    """

    AMDDEVCLOUD = "amddevcloud"
    AWS = "aws"
    AZURE = "azure"
    CLOUDRIFT = "cloudrift"
    CRUSOE = "crusoe"
    CUDO = "cudo"
    DATACRUNCH = "datacrunch"
    DIGITALOCEAN = "digitalocean"
    DSTACK = "dstack"
    GCP = "gcp"
    HOTAISLE = "hotaisle"
    JARVISLABS = "jarvislabs"
    KUBERNETES = "kubernetes"
    LAMBDA = "lambda"
    REMOTE = "remote"
    NEBIUS = "nebius"
    OCI = "oci"
    RUNPOD = "runpod"
    TENSORDOCK = "tensordock"
    VASTAI = "vastai"
    VERDA = "verda"
    VULTR = "vultr"

    def visit(
        self,
        amddevcloud: typing.Callable[[], T_Result],
        aws: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
        cloudrift: typing.Callable[[], T_Result],
        crusoe: typing.Callable[[], T_Result],
        cudo: typing.Callable[[], T_Result],
        datacrunch: typing.Callable[[], T_Result],
        digitalocean: typing.Callable[[], T_Result],
        dstack: typing.Callable[[], T_Result],
        gcp: typing.Callable[[], T_Result],
        hotaisle: typing.Callable[[], T_Result],
        jarvislabs: typing.Callable[[], T_Result],
        kubernetes: typing.Callable[[], T_Result],
        lambda_: typing.Callable[[], T_Result],
        remote: typing.Callable[[], T_Result],
        nebius: typing.Callable[[], T_Result],
        oci: typing.Callable[[], T_Result],
        runpod: typing.Callable[[], T_Result],
        tensordock: typing.Callable[[], T_Result],
        vastai: typing.Callable[[], T_Result],
        verda: typing.Callable[[], T_Result],
        vultr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackendType.AMDDEVCLOUD:
            return amddevcloud()
        if self is BackendType.AWS:
            return aws()
        if self is BackendType.AZURE:
            return azure()
        if self is BackendType.CLOUDRIFT:
            return cloudrift()
        if self is BackendType.CRUSOE:
            return crusoe()
        if self is BackendType.CUDO:
            return cudo()
        if self is BackendType.DATACRUNCH:
            return datacrunch()
        if self is BackendType.DIGITALOCEAN:
            return digitalocean()
        if self is BackendType.DSTACK:
            return dstack()
        if self is BackendType.GCP:
            return gcp()
        if self is BackendType.HOTAISLE:
            return hotaisle()
        if self is BackendType.JARVISLABS:
            return jarvislabs()
        if self is BackendType.KUBERNETES:
            return kubernetes()
        if self is BackendType.LAMBDA:
            return lambda_()
        if self is BackendType.REMOTE:
            return remote()
        if self is BackendType.NEBIUS:
            return nebius()
        if self is BackendType.OCI:
            return oci()
        if self is BackendType.RUNPOD:
            return runpod()
        if self is BackendType.TENSORDOCK:
            return tensordock()
        if self is BackendType.VASTAI:
            return vastai()
        if self is BackendType.VERDA:
            return verda()
        if self is BackendType.VULTR:
            return vultr()
