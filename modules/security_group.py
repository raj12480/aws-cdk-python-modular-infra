from aws_cdk import aws_ec2 as ec2

def create_security_group(scope, vpc, name, ingress_rules):
    sg = ec2.SecurityGroup(scope, name, vpc=vpc)

    for rule in ingress_rules:
        sg.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(rule),
            description=f"Allow port {rule}"
        )

    return sg