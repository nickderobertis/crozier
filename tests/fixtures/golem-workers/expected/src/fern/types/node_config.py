

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .importable_element import ImportableElement
from .market_config import MarketConfig


class NodeConfig(UniversalBaseModel):
    """
    Definition of the details related to node creation.
    """

    market_config: typing.Optional[MarketConfig] = None
    sidecars: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable Sidecars that will be started with the node.
            
            Built-in sidecars:
              * `golem_workers.sidecars.ActivityStateMonitorClusterNodeSidecar` (added automatically to all nodes)
              * `golem_workers.sidecars.SshPortTunnelSidecar`
              * `golem_workers.sidecars.WebsocatPortTunnelSidecar`
            
    """

    on_start_commands: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable work functions to run when activity is about to be started.
            
            Built-in commands:
              * `golem_workers.work.deploy_and_start_activity`
              * `golem_workers.work.prepare_and_run_ssh_server`
              * `golem_workers.work.run_in_shell`
              * `golem_workers.work.stop_activity`
            
    """

    on_stop_commands: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable work functions to run when activity is about to be stopped.
            
            Built-in commands:
              * `golem_workers.work.deploy_and_start_activity`
              * `golem_workers.work.prepare_and_run_ssh_server`
              * `golem_workers.work.run_in_shell`
              * `golem_workers.work.stop_activity`
            
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
