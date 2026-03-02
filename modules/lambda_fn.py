from aws_cdk import (
    Duration,
    aws_lambda as _lambda,
    aws_ec2 as ec2,
)
from constructs import Construct


def create_lambda(
    scope: Construct,
    id: str,
    config: dict,
    vpc: ec2.IVpc | None = None,
) -> _lambda.Function:
    return _lambda.Function(
        scope,
        id,
        function_name=config["function_name"],
        runtime=_lambda.Runtime.PYTHON_3_10,
        handler=config["handler"],
        code=_lambda.Code.from_asset(config.get("code_path", "lambda")),
        memory_size=config.get("memory_size", 128),
        timeout=Duration.seconds(config.get("timeout", 30)),
        environment=config.get("environment", {}),
        vpc=vpc,
    )