from azure.identity import ClientSecretCredential
from azure.mgmt.compute import ComputeManagementClient
from azure.mgmt.subscription import SubscriptionClient
import os
from dotenv import load_dotenv

load_dotenv()

credential = ClientSecretCredential(
    tenant_id=os.environ["AZURE_TENANT_ID"],
    client_id=os.environ["AZURE_CLIENT_ID"],
    client_secret=os.environ["AZURE_CLIENT_SECRET"],
)

sub_client = SubscriptionClient(credential)

for sub in sub_client.subscriptions.list():
    print(f"\n=== Subscription: {sub.display_name} ({sub.subscription_id}) ===")
    compute_client = ComputeManagementClient(credential, sub.subscription_id)
    for vm in compute_client.virtual_machines.list_all():
        print({
            "name": vm.name,
            "location": vm.location,
            "vmSize": vm.hardware_profile.vm_size,
            "id": vm.id
        })
