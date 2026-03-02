from aws_cdk import aws_ec2 as ec2

def create_vpc(scope, name, cidr, azs, nat_gateways):
    return ec2.Vpc(
        scope,
        name,
        cidr=cidr,
        max_azs=azs,
        nat_gateways=nat_gateways,
        subnet_configuration=[
            ec2.SubnetConfiguration(
                name="public",
                subnet_type=ec2.SubnetType.PUBLIC
            ),
            ec2.SubnetConfiguration(
                name="private",
                subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS
            )
        ]
    )