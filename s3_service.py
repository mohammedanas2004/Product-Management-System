import boto3
from config import (AWS_ACCESS_KEY_ID,AWS_SECRET_ACCESS_KEY,AWS_BUCKET_NAME, AWS_REGION,)
s3_client = boto3.client("s3",aws_access_key_id=AWS_ACCESS_KEY_ID, aws_secret_access_key=AWS_SECRET_ACCESS_KEY,region_name=AWS_REGION)
def upload_file_to_s3(file_path: str, object_name: str):
    s3_client.upload_file(file_path, AWS_BUCKET_NAME, object_name)
    return ( f"https://{AWS_BUCKET_NAME}.s3."f"{AWS_REGION}.amazonaws.com/{object_name}")
def delete_file_from_s3(object_name: str):
    s3_client.delete_object( Bucket=AWS_BUCKET_NAME, Key=object_name)
       
       
    