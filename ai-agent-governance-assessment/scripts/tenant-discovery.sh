#!/bin/bash
set -euo pipefail
mkdir -p evidence

echo "Collecting subscription information..."
az account show --query "{State:state,Environment:environmentName}" -o json > evidence/subscription.json

echo "Collecting licence inventory..."
az rest --method GET --url "https://graph.microsoft.com/v1.0/subscribedSkus" --query "value[].{License:skuPartNumber,Status:capabilityStatus}" -o json > evidence/licences.json

echo "Collecting AI resource inventory..."
az cognitiveservices account list --query "[].{Name:name,Type:kind,Region:location}" -o json > evidence/ai-resources.json

echo "Collecting storage inventory..."
az storage account list --query "[].{Name:name,HTTPS:enableHttpsTrafficOnly,PublicBlobAccess:allowBlobPublicAccess,MinimumTLS:minimumTlsVersion}" -o json > evidence/storage-security.json

echo "Discovery completed."
ls -lh evidence/
