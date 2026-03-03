from aws_cdk import aws_ec2 as ec2

def create_security_group(scope, vpc, config, name):
    sg = ec2.SecurityGroup(
        scope,
        name,
        vpc=vpc,
        allow_all_outbound=True
    )

    for cidr in config["security"]["allowed_cidrs"]:
        sg.add_ingress_rule(
            ec2.Peer.ipv4(cidr),
            ec2.Port.tcp(3306)
        )

    return sg