from aws_cdk import Duration
from aws_cdk import aws_lambda as _lambda

def create_lambda(scope, name, lambda_cfg, env_vars, vpc):
    return _lambda.Function(
        scope,
        name,
        runtime=_lambda.Runtime.PYTHON_3_11,
        handler=lambda_cfg["handler"],
        code=_lambda.Code.from_asset(lambda_cfg["code_path"]),
        memory_size=lambda_cfg["memory_size"],
        timeout=Duration.seconds(lambda_cfg["timeout_seconds"]),
        environment=env_vars,
        vpc=vpc
    )