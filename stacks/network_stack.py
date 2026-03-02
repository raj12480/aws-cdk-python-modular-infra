from aws_cdk import Stack
from modules.vpc import create_vpc

class NetworkStack(Stack):
    def __init__(self, scope, id, config, **kwargs):
        super().__init__(scope, id, **kwargs)

        self.vpc = create_vpc(
            self,
            "app-vpc",
            config["vpc"]["cidr"],
            config["vpc"]["azs"],
            config["vpc"]["nat_gateways"]
        )