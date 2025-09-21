# views.py
import boto3
from botocore.exceptions import ClientError
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(["GET"])
def generate_presigned_url(request):
    file_name = request.query_params.get("fileName")
    file_type = request.query_params.get("fileType", "application/octet-stream")  # default type

    if not file_name:
        return Response({"error": "fileName is required"}, status=status.HTTP_400_BAD_REQUEST)

    s3_client = boto3.client(
        "s3",
        region_name=settings.AWS_S3_REGION_NAME,
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
    )

    try:
        # Using presigned POST for easier client uploads
        presigned_post = s3_client.generate_presigned_post(
            Bucket=settings.AWS_STORAGE_BUCKET_NAME,
            Key=f"uploads/{file_name}",
            Fields={"Content-Type": file_type},
            Conditions=[
                {"Content-Type": file_type}
            ],
            ExpiresIn=300  # 5 minutes
        )
        
        file_url = f"https://{settings.AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com/uploads/{file_name}"

        return Response({"presignedPost": presigned_post, "fileUrl": file_url})

    except ClientError as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
