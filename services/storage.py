from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
import os

def upload_file_to_blob(file_obj):
    """
    Uploads an in-memory Flask file object to Azure Blob Storage.
    """
    try:
        account_url = os.getenv("AZURE_STORAGE_ACCOUNT_URL")
        container_name = os.getenv("AZURE_STORAGE_CONTAINER_NAME")

        credential = DefaultAzureCredential()
        blob_service_client = BlobServiceClient(account_url=account_url, credential=credential)
        container_client = blob_service_client.get_container_client(container_name)

        blob_client = container_client.get_blob_client(file_obj.filename)
        blob_client.upload_blob(file_obj.stream, overwrite=True)

        blob_url = f"{account_url}{container_name}/{file_obj.filename}"
        print(f"✅ File uploaded successfully: {blob_url}")
        return blob_url

    except Exception as e:
        print(f"❌ Error uploading file: {e}")
        raise
