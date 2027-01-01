

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceRouteRouteServiceItemName(enum.StrEnum):
    """
    The follow list details the accepted `name` values and their corresponding service description.
    - `autofocus` = AutoFocus Cloud
    - `crl-status` = CRL servers
    - `data-services` = Data Services
    - `ddns` = DDNS server(s)
    - `deployments` = Panorama pushed updates
    - `dns` = DNS server(s)
    - `edl-updates` = External Dynamic List update server
    - `email` = SMTP gateway(s)
    - `hsm` = Hardware Security Module server(s)
    - `http` = HTTP Forwarding server(s)
    - `iot` = IOT service-route
    - `kerberos` = Kerberos server
    - `ldap` = LDAP server
    - `mdm` = MDM servers
    - `mfa` = Multi-Factor Authentication
    - `netflow` = Netflow server(s)
    - `ntp` = NTP server(s)
    - `paloalto-networks-services` = Palo Alto Networks Services
    - `panorama` = Panorama server
    - `panorama-log-forwarding` = Panorama Log Forwarding
    - `proxy` = Proxy server
    - `radius` = RADIUS server
    - `scep` = SCEP
    - `snmp` = SNMP server(s)
    - `syslog` = Syslog server(s)
    - `tacplus` = TACACS+ server
    - `uid-`agent = UID agent(s)
    - `url-`updates = URL update server
    - `vmmonitor` = VM monitor
    - `wildfire-`private = WildFire Appliance
    - `ztp` = ZTP and Auto-VPN DDNS
    """

    AUTOFOCUS = "autofocus"
    CRL_STATUS = "crl-status"
    DATA_SERVICES = "data-services"
    DDNS = "ddns"
    DEPLOYMENTS = "deployments"
    DNS = "dns"
    EDL_UPDATES = "edl-updates"
    EMAIL = "email"
    HSM = "hsm"
    HTTP = "http"
    IOT = "iot"
    KERBEROS = "kerberos"
    LDAP = "ldap"
    MDM = "mdm"
    MFA = "mfa"
    NETFLOW = "netflow"
    NTP = "ntp"
    PALOALTO_NETWORKS_SERVICES = "paloalto-networks-services"
    PANORAMA = "panorama"
    PANORAMA_LOG_FORWARDING = "panorama-log-forwarding"
    PROXY = "proxy"
    RADIUS = "radius"
    SCEP = "scep"
    SNMP = "snmp"
    SYSLOG = "syslog"
    TACPLUS = "tacplus"
    UID_AGENT = "uid-agent"
    URL_UPDATES = "url-updates"
    VMMONITOR = "vmmonitor"
    WILDFIRE_PRIVATE = "wildfire-private"
    ZTP = "ztp"

    def visit(
        self,
        autofocus: typing.Callable[[], T_Result],
        crl_status: typing.Callable[[], T_Result],
        data_services: typing.Callable[[], T_Result],
        ddns: typing.Callable[[], T_Result],
        deployments: typing.Callable[[], T_Result],
        dns: typing.Callable[[], T_Result],
        edl_updates: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        hsm: typing.Callable[[], T_Result],
        http: typing.Callable[[], T_Result],
        iot: typing.Callable[[], T_Result],
        kerberos: typing.Callable[[], T_Result],
        ldap: typing.Callable[[], T_Result],
        mdm: typing.Callable[[], T_Result],
        mfa: typing.Callable[[], T_Result],
        netflow: typing.Callable[[], T_Result],
        ntp: typing.Callable[[], T_Result],
        paloalto_networks_services: typing.Callable[[], T_Result],
        panorama: typing.Callable[[], T_Result],
        panorama_log_forwarding: typing.Callable[[], T_Result],
        proxy: typing.Callable[[], T_Result],
        radius: typing.Callable[[], T_Result],
        scep: typing.Callable[[], T_Result],
        snmp: typing.Callable[[], T_Result],
        syslog: typing.Callable[[], T_Result],
        tacplus: typing.Callable[[], T_Result],
        uid_agent: typing.Callable[[], T_Result],
        url_updates: typing.Callable[[], T_Result],
        vmmonitor: typing.Callable[[], T_Result],
        wildfire_private: typing.Callable[[], T_Result],
        ztp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServiceRouteRouteServiceItemName.AUTOFOCUS:
            return autofocus()
        if self is ServiceRouteRouteServiceItemName.CRL_STATUS:
            return crl_status()
        if self is ServiceRouteRouteServiceItemName.DATA_SERVICES:
            return data_services()
        if self is ServiceRouteRouteServiceItemName.DDNS:
            return ddns()
        if self is ServiceRouteRouteServiceItemName.DEPLOYMENTS:
            return deployments()
        if self is ServiceRouteRouteServiceItemName.DNS:
            return dns()
        if self is ServiceRouteRouteServiceItemName.EDL_UPDATES:
            return edl_updates()
        if self is ServiceRouteRouteServiceItemName.EMAIL:
            return email()
        if self is ServiceRouteRouteServiceItemName.HSM:
            return hsm()
        if self is ServiceRouteRouteServiceItemName.HTTP:
            return http()
        if self is ServiceRouteRouteServiceItemName.IOT:
            return iot()
        if self is ServiceRouteRouteServiceItemName.KERBEROS:
            return kerberos()
        if self is ServiceRouteRouteServiceItemName.LDAP:
            return ldap()
        if self is ServiceRouteRouteServiceItemName.MDM:
            return mdm()
        if self is ServiceRouteRouteServiceItemName.MFA:
            return mfa()
        if self is ServiceRouteRouteServiceItemName.NETFLOW:
            return netflow()
        if self is ServiceRouteRouteServiceItemName.NTP:
            return ntp()
        if self is ServiceRouteRouteServiceItemName.PALOALTO_NETWORKS_SERVICES:
            return paloalto_networks_services()
        if self is ServiceRouteRouteServiceItemName.PANORAMA:
            return panorama()
        if self is ServiceRouteRouteServiceItemName.PANORAMA_LOG_FORWARDING:
            return panorama_log_forwarding()
        if self is ServiceRouteRouteServiceItemName.PROXY:
            return proxy()
        if self is ServiceRouteRouteServiceItemName.RADIUS:
            return radius()
        if self is ServiceRouteRouteServiceItemName.SCEP:
            return scep()
        if self is ServiceRouteRouteServiceItemName.SNMP:
            return snmp()
        if self is ServiceRouteRouteServiceItemName.SYSLOG:
            return syslog()
        if self is ServiceRouteRouteServiceItemName.TACPLUS:
            return tacplus()
        if self is ServiceRouteRouteServiceItemName.UID_AGENT:
            return uid_agent()
        if self is ServiceRouteRouteServiceItemName.URL_UPDATES:
            return url_updates()
        if self is ServiceRouteRouteServiceItemName.VMMONITOR:
            return vmmonitor()
        if self is ServiceRouteRouteServiceItemName.WILDFIRE_PRIVATE:
            return wildfire_private()
        if self is ServiceRouteRouteServiceItemName.ZTP:
            return ztp()
