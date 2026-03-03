from aws_cdk import Duration, RemovalPolicy
from aws_cdk import aws_rds as rds
from aws_cdk import aws_ec2 as ec2
from aws_cdk import aws_secretsmanager as secretsmanager

def create_rds(scope, vpc, sg, config):
    secret = secretsmanager.Secret(
        scope,
        "DbSecret",
        generate_secret_string=secretsmanager.SecretStringGenerator(
            secret_string_template='{"username":"admin"}',
            generate_string_key="password",
            exclude_punctuation=True
        )
    )

    db = rds.DatabaseInstance(
        scope,
        "RdsInstance",
        engine=rds.DatabaseInstanceEngine.mysql(
            version=rds.MysqlEngineVersion.VER_8_0
        ),
        vpc=vpc,
        credentials=rds.Credentials.from_secret(secret),
        instance_type=ec2.InstanceType(config["instance"]["class"]),
        allocated_storage=config["instance"]["allocated_storage"],
        max_allocated_storage=config["instance"]["max_allocated_storage"],
        multi_az=config["instance"]["multi_az"],
        publicly_accessible=config["instance"]["publicly_accessible"],
        security_groups=[sg],
        database_name=config["name"],
        port=config["port"],
        backup_retention=Duration.days(config["backup"]["retention_days"]),
        deletion_protection=config["backup"]["deletion_protection"],
        removal_policy=RemovalPolicy.DESTROY
    )

    return db, secret