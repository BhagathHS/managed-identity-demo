
# Azure Managed Identity Demo

## Project Overview
This project demonstrates passwordless authentication using Azure Managed Identity.

A Python application hosted on Azure App Service accesses Azure Blob Storage without storing storage account keys or credentials in the application.

## Technologies Used
- Python
- Flask
- Azure App Service
- Azure Managed Identity
- Azure Blob Storage
- Azure Identity SDK

## Working
1. Deploy the Python application to Azure App Service.
2. Enable System-assigned Managed Identity.
3. Assign the Storage Blob Data Reader role.
4. Authenticate using Azure Managed Identity.
5. Read a text file from Azure Blob Storage.

## Successful Output
Authentication Successful!

Authenticated using Azure Managed Identity.

The application successfully reads the contents of sample.txt from Azure Blob Storage.

## Author
Bhagath HS
