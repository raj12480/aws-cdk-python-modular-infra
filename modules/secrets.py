from aws_cdk import aws_secretsmanager as secretsmanager
from constructs import Construct


def create_db_secret(scope: Construct, name: str, username: str):
    return secretsmanager.Secret(
        scope,
        name,
        generate_secret_string=secretsmanager.SecretStringGenerator(
            secret_string_template=f'{{"username":"{username}"}}',
            generate_string_key="password",
            password_length=32,
            exclude_punctuation=True  # ✅ Only letters + numbers
        )
    )    