from google.cloud import storage
from google.auth.exceptions import DefaultCredentialsError
from typing import Optional

def get_gcs_client() -> Optional[storage.Client]:
    """
    Tenta criar o client GCS. Se as credenciais não estiverem configuradas,
    retorna None (modo desenvolvimento).
    """
    try:
        return storage.Client()
    except DefaultCredentialsError:
        return None

def generate_upload_signed_url_v4(bucket_name: str, blob_name: str, expiration: int = 3600):
    client = get_gcs_client()
    if client is None:
        raise RuntimeError(
            "GCS credentials not found. To use GCS features locally set GOOGLE_APPLICATION_CREDENTIALS "
            "or configure a Service Account."
        )
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    return blob.generate_signed_url(expiration=expiration, method="PUT")

def generate_download_signed_url_v4(bucket_name: str, blob_name: str, expiration: int = 3600):
    client = get_gcs_client()
    if client is None:
        raise RuntimeError(
            "GCS credentials not found. To use GCS features locally set GOOGLE_APPLICATION_CREDENTIALS "
            "or configure a Service Account."
        )
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    return blob.generate_signed_url(expiration=expiration, method="GET")


