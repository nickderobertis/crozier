

DatabaseTokenAccessToken = str
"""
The access token that can be used to authenticate query and write requests to the cluster

The access token is never stored by InfluxDB and is only returned once when the token is created. If the access token is lost, a new token must be created.
"""
