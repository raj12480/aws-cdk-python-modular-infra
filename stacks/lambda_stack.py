from aws_cdk import Stack
from modules.lambda_fn import create_lambda

class LambdaStack(Stack):
    def __init__(self, scope, id, config, vpc, db_secret, **kwargs):
        super().__init__(scope, id, **kwargs)

        fn = create_lambda(
            self,
            "AppLambda",
            config["lambda"]["function"],
            config["lambda"]["environment_variables"],
            vpc
        )

        db_secret.grant_read(fn)