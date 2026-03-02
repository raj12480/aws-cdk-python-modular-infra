from aws_cdk import Stack
from constructs import Construct
from aws_cdk.aws_secretsmanager import ISecret
from aws_cdk.aws_ec2 import IVpc
from modules.lambda_fn import create_lambda


class LambdaStack(Stack):
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        config: dict,
        vpc: IVpc,
        db_secret: ISecret | None = None,
        **kwargs,
    ):
        super().__init__(scope, id, **kwargs)

        fn = create_lambda(
            scope=self,
            id="AppLambda",
            config=config["lambda"],
            vpc=vpc,
        )

        if db_secret:
            db_secret.grant_read(fn)