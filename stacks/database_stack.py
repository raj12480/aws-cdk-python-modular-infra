from aws_cdk import Stack
from modules.secrets import create_db_secret
from modules.security_group import create_security_group
from modules.rds import create_mysql_rds

class DatabaseStack(Stack):
    def __init__(self, scope, id, config, vpc, **kwargs):
        super().__init__(scope, id, **kwargs)

        self.db_secret = create_db_secret(self, "db-secret", "dbadmin")

        sg = create_security_group(
            self,
            vpc,
            "db-sg",
            [config["database"]["port"]]
        )

        self.db = create_mysql_rds(
            self,
            vpc,
            self.db_secret,
            config["database"],
            sg
        )