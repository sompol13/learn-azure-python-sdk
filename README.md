# learn-azure-python-sdk

## Prerequisites

1. Copy `.env` and fill in your Azure service principal credentials:

```bash
cp .env .env
```

```env
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret
```

2. Install dependencies:

```bash
uv sync
```

## Development

```bash
uv run python list_vms.py
```
