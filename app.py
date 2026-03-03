import yaml
from aws_cdk import App, Environment
from stacks.network_stack import NetworkStack
from stacks.database_stack import DatabaseStack
from stacks.lambda_stack import LambdaStack

app = App()

env_name = app.node.try_get_context("env") or "dev"

with open("config/config.yml") as f:
    full_config = yaml.safe_load(f)

config = full_config["environments"][env_name]

aws_env = Environment(
    account=config["metadata"]["account_id"],
    region=config["metadata"]["region"]
)

network = NetworkStack(
    app,
    f"{env_name}-network",
    config=config,
    env=aws_env
)

database = DatabaseStack(
    app,
    f"{env_name}-database",
    config=config,
    vpc=network.vpc,
    env=aws_env
)

LambdaStack(
    app,
    f"{env_name}-lambda",
    config=config,
    vpc=network.vpc,
    db_secret=database.db_secret,
    env=aws_env
)

app.synth()