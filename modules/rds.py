from aws_cdk import aws_rds as rds
from aws_cdk import aws_ec2 as ec2

def create_mysql_rds(scope, vpc, secret, config, sg):
    return rds.DatabaseInstance(
        scope,
        "rds-instance",
        engine=rds.DatabaseInstanceEngine.mysql(
            version=rds.MysqlEngineVersion.VER_8_0
        ),
        vpc=vpc,
        credentials=rds.Credentials.from_secret(secret),
        instance_type=ec2.InstanceType(config["instance_class"]),
        allocated_storage=config["allocated_storage"],
        database_name=config["db_name"],
        port=config["port"],
        security_groups=[sg],
        multi_az=False,
        deletion_protection=False
    )