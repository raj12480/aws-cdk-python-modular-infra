from aws_cdk import Stack
from aws_cdk import aws_ec2 as ec2

class NetworkStack(Stack):
    def __init__(self, scope, id, config, **kwargs):
        super().__init__(scope, id, **kwargs)

        vpc_cfg = config["network"]["vpc"]

        self.vpc = ec2.Vpc(
            self,
            "Vpc",
            cidr=vpc_cfg["cidr"],
            max_azs=vpc_cfg["availability_zones"],
            nat_gateways=vpc_cfg["nat_gateways"],
            enable_dns_support=vpc_cfg["enable_dns_support"],
            enable_dns_hostnames=vpc_cfg["enable_dns_hostnames"]
        )