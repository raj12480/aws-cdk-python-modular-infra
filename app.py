import aws_cdk as cdk
import yaml

from stacks.network_stack import NetworkStack
from stacks.database_stack import DatabaseStack
from stacks.lambda_stack import LambdaStack

app = cdk.App()

env_name = app.node.try_get_context("env")
if not env_name:
    raise Exception("Pass environment: cdk deploy --context env=dev")

config = yaml.safe_load(open(f"config/{env_name}.yml"))

aws_env = cdk.Environment(
    account="873739387671",
    region=config["region"]
)

network = NetworkStack(app, f"{env_name}-network-1", config, env=aws_env)

network = NetworkStack(app, f"{env_name}-network-2", config, env=aws_env)


database = DatabaseStack(
    app,
    f"{env_name}-database",
    config,
    vpc=network.vpc,
    env=aws_env
)

LambdaStack(
    app,
    f"{env_name}-lambda",
    config=config,
    vpc=network.vpc,
    db_secret=database.db_secret,
    env=aws_env,
)

app.synth()

# #!/usr/bin/env python3
# import os

# import aws_cdk as cdk

# from aws_cdk_infra.aws_cdk_infra_stack import AwsCdkInfraStack


# app = cdk.App()
# AwsCdkInfraStack(app, "AwsCdkInfraStack",
#     # If you don't specify 'env', this stack will be environment-agnostic.
#     # Account/Region-dependent features and context lookups will not work,
#     # but a single synthesized template can be deployed anywhere.

#     # Uncomment the next line to specialize this stack for the AWS Account
#     # and Region that are implied by the current CLI configuration.

#     #env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region=os.getenv('CDK_DEFAULT_REGION')),

#     # Uncomment the next line if you know exactly what Account and Region you
#     # want to deploy the stack to. */

#     #env=cdk.Environment(account='123456789012', region='us-east-1'),

#     # For more information, see https://docs.aws.amazon.com/cdk/latest/guide/environments.html
#     )

# app.synth()
