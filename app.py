
from flask import Flask
from azure.identity import ManagedIdentityCredential
from azure.storage.blob import BlobServiceClient
from html import escape

app = Flask(__name__)

@app.route("/")
def home():
    try:
        # Authenticate using App Service Managed Identity
        credential = ManagedIdentityCredential()

        # Connect to Azure Blob Storage
        account_url = "https://midentitydemo17.blob.core.windows.net"

        blob_service = BlobServiceClient(
            account_url=account_url,
            credential=credential
        )

        # Access the uploaded file
        blob_client = blob_service.get_blob_client(
            container="demo-files",
            blob="sample.txt"
        )

        content = blob_client.download_blob().readall().decode("utf-8")

        return f"""
        <h1>Managed Identity Demo</h1>
        <h2>Authentication Successful!</h2>
        <p>Authenticated using Azure Managed Identity.</p>
        <h3>Blob File Content:</h3>
        <pre>{escape(content)}</pre>
        """

    except Exception:
        app.logger.exception("Blob access failed")
        return "<h2>Authentication or Blob Access Failed</h2>", 500
