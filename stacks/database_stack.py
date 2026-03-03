from aws_cdk import Stack
from modules.security_group import create_security_group
from modules.rds import create_rds

class DatabaseStack(Stack):
    def __init__(self, scope, id, config, vpc, **kwargs):
        super().__init__(scope, id, **kwargs)

        sg = create_security_group(
            self,
            vpc,
            config,
            "DatabaseSG"
        )

        self.db, self.db_secret = create_rds(
            self,
            vpc,
            sg,
            config["database"]
        )