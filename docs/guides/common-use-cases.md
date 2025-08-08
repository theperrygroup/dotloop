# Common Use Cases

This guide covers the most common real estate workflows and use cases when working with the Dotloop Python API wrapper. Each example includes complete, working code that you can adapt for your specific needs.

## Table of Contents

1. [Setting Up a New Real Estate Transaction](#setting-up-a-new-real-estate-transaction)
2. [Managing Contacts and Participants](#managing-contacts-and-participants)
3. [Document Management](#document-management)
4. [Loop Status Management](#loop-status-management)
5. [Bulk Operations](#bulk-operations)
6. [Reporting and Analytics](#reporting-and-analytics)
7. [Webhook Integration](#webhook-integration)
8. [Profile and Team Management](#profile-and-team-management)

## Setting Up a New Real Estate Transaction

### Complete Purchase Transaction Setup

```python
from dotloop import (
    DotloopClient,
    TransactionType,
    LoopStatus,
    ParticipantRole
)

def create_purchase_transaction(
    property_address: str,
    buyer_info: dict,
    agent_info: dict,
    profile_id: int,
    purchase_price: float = None
):
    """Create a complete purchase transaction with all participants."""
    
    client = DotloopClient()
    
    # Parse address
    address_parts = property_address.split()
    street_number = address_parts[0]
    street_name = " ".join(address_parts[1:])
    
    # Create the loop with property and participant details
    loop = client.loop_it.create_loop(
        name=f"{property_address} - Purchase",
        transaction_type=TransactionType.PURCHASE_OFFER,
        status=LoopStatus.PRE_OFFER,
        profile_id=profile_id,
        
        # Property information
        street_number=street_number,
        street_name=street_name,
        city=buyer_info.get("city", ""),
        state=buyer_info.get("state", ""),
        zip_code=buyer_info.get("zip_code", ""),
        
        # Financial information
        purchase_price=purchase_price,
        
        # Participants
        participants=[
            {
                "fullName": f"{buyer_info['first_name']} {buyer_info['last_name']}",
                "email": buyer_info["email"],
                "phone": buyer_info.get("phone", ""),
                "role": ParticipantRole.BUYER.value
            },
            {
                "fullName": f"{agent_info['first_name']} {agent_info['last_name']}",
                "email": agent_info["email"],
                "phone": agent_info.get("phone", ""),
                "role": ParticipantRole.BUYING_AGENT.value
            }
        ]
    )
    
    print(f"Created purchase transaction: {loop['data']['loopUrl']}")
    return loop

# Example usage
buyer = {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "phone": "+1 (555) 123-4567",
    "city": "San Francisco",
    "state": "CA",
    "zip_code": "94105"
}

agent = {
    "first_name": "Jane",
    "last_name": "Smith",
    "email": "jane.smith@realty.com",
    "phone": "+1 (555) 987-6543"
}

transaction = create_purchase_transaction(
    property_address="123 Main Street",
    buyer_info=buyer,
    agent_info=agent,
    profile_id=123,
    purchase_price=750000.00
)
```

### Listing Setup

```python
def create_listing_transaction(
    property_address: str,
    seller_info: dict,
    listing_agent_info: dict,
    profile_id: int,
    listing_price: float = None
):
    """Create a property listing transaction."""
    
    client = DotloopClient()
    
    # Parse address
    address_parts = property_address.split()
    street_number = address_parts[0]
    street_name = " ".join(address_parts[1:])
    
    loop = client.loop_it.create_loop(
        name=f"{property_address} - Listing",
        transaction_type=TransactionType.LISTING_FOR_SALE,
        status=LoopStatus.PRE_LISTING,
        profile_id=profile_id,
        
        # Property information
        street_number=street_number,
        street_name=street_name,
        city=seller_info.get("city", ""),
        state=seller_info.get("state", ""),
        zip_code=seller_info.get("zip_code", ""),
        
        # Financial information
        listing_price=listing_price,
        
        # Participants
        participants=[
            {
                "fullName": f"{seller_info['first_name']} {seller_info['last_name']}",
                "email": seller_info["email"],
                "phone": seller_info.get("phone", ""),
                "role": ParticipantRole.SELLER.value
            },
            {
                "fullName": f"{listing_agent_info['first_name']} {listing_agent_info['last_name']}",
                "email": listing_agent_info["email"],
                "phone": listing_agent_info.get("phone", ""),
                "role": ParticipantRole.LISTING_AGENT.value
            }
        ]
    )
    
    return loop
```

## Managing Contacts and Participants

### Contact Management System

```python
class ContactManager:
    def __init__(self, client: DotloopClient):
        self.client = client
    
    def create_contact_from_lead(self, lead_data: dict):
        """Create a contact from lead information."""
        try:
            contact = self.client.contact.create_contact(
                first_name=lead_data["first_name"],
                last_name=lead_data["last_name"],
                email=lead_data["email"],
                phone=lead_data.get("phone"),
                company=lead_data.get("company"),
                address=lead_data.get("address"),
                city=lead_data.get("city"),
                state=lead_data.get("state"),
                zip_code=lead_data.get("zip_code")
            )
            
            print(f"Created contact: {contact['data']['id']}")
            return contact
            
        except ValidationError as e:
            print(f"Contact creation failed: {e}")
            return None
    
    def find_or_create_contact(self, email: str, contact_data: dict):
        """Find existing contact by email or create new one."""
        # Search for existing contact
        contacts = self.client.contact.list_contacts()
        
        for contact in contacts['data']:
            if contact.get('email', '').lower() == email.lower():
                print(f"Found existing contact: {contact['id']}")
                return contact
        
        # Create new contact if not found
        return self.create_contact_from_lead(contact_data)
    
    def add_contact_to_loop(self, contact_id: int, profile_id: int, loop_id: int, role: ParticipantRole):
        """Add an existing contact as a participant to a loop."""
        # Get contact details
        contact = self.client.contact.get_contact(contact_id)
        contact_data = contact['data']
        
        # Add as participant
        participant = self.client.participant.add_participant(
            profile_id=profile_id,
            loop_id=loop_id,
            full_name=f"{contact_data['firstName']} {contact_data['lastName']}",
            email=contact_data.get('email', ''),
            phone=contact_data.get('phone', ''),
            role=role
        )
        
        return participant

# Usage
client = DotloopClient()
contact_manager = ContactManager(client)

# Create contact from lead
lead = {
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice.johnson@example.com",
    "phone": "+1 (555) 234-5678",
    "company": "Johnson Enterprises"
}

contact = contact_manager.create_contact_from_lead(lead)

# Add to existing loop
if contact:
    contact_manager.add_contact_to_loop(
        contact_id=contact['data']['id'],
        profile_id=123,
        loop_id=456,
        role=ParticipantRole.BUYER
    )
```

### Bulk Participant Management

```python
def add_transaction_team(profile_id: int, loop_id: int, team_members: list):
    """Add multiple participants to a transaction."""
    
    client = DotloopClient()
    added_participants = []
    
    for member in team_members:
        try:
            participant = client.participant.add_participant(
                profile_id=profile_id,
                loop_id=loop_id,
                full_name=member["name"],
                email=member["email"],
                phone=member.get("phone", ""),
                role=member["role"]
            )
            
            added_participants.append(participant)
            print(f"Added {member['name']} as {member['role']}")
            
        except Exception as e:
            print(f"Failed to add {member['name']}: {e}")
    
    return added_participants

# Example: Add complete transaction team
team = [
    {
        "name": "Bob Wilson",
        "email": "bob.wilson@example.com",
        "phone": "+1 (555) 345-6789",
        "role": ParticipantRole.SELLER
    },
    {
        "name": "Carol Brown",
        "email": "carol.brown@titleco.com",
        "phone": "+1 (555) 456-7890",
        "role": ParticipantRole.TITLE_COMPANY
    },
    {
        "name": "David Lee",
        "email": "david.lee@bank.com",
        "phone": "+1 (555) 567-8901",
        "role": ParticipantRole.LENDER
    }
]

participants = add_transaction_team(
    profile_id=123,
    loop_id=456,
    team_members=team
)
```

## Document Management

### Document Upload and Organization

```python
import os
from pathlib import Path

class DocumentManager:
    def __init__(self, client: DotloopClient):
        self.client = client
    
    def upload_document_to_loop(
        self, 
        profile_id: int, 
        loop_id: int, 
        file_path: str, 
        document_name: str = None,
        folder_id: int = None
    ):
        """Upload a document to a specific loop."""
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Use filename if no document name provided
        if not document_name:
            document_name = Path(file_path).name
        
        try:
            with open(file_path, 'rb') as file:
                document = self.client.document.upload_document(
                    profile_id=profile_id,
                    loop_id=loop_id,
                    file=file,
                    name=document_name,
                    folder_id=folder_id
                )
            
            print(f"Uploaded document: {document_name}")
            return document
            
        except Exception as e:
            print(f"Failed to upload {document_name}: {e}")
            return None
    
    def create_document_folder(self, profile_id: int, loop_id: int, folder_name: str):
        """Create a folder for organizing documents."""
        try:
            folder = self.client.folder.create_folder(
                profile_id=profile_id,
                loop_id=loop_id,
                name=folder_name
            )
            
            print(f"Created folder: {folder_name}")
            return folder
            
        except Exception as e:
            print(f"Failed to create folder {folder_name}: {e}")
            return None
    
    def upload_transaction_documents(
        self, 
        profile_id: int, 
        loop_id: int, 
        documents_folder: str
    ):
        """Upload all documents from a folder to a transaction."""
        
        if not os.path.exists(documents_folder):
            raise FileNotFoundError(f"Folder not found: {documents_folder}")
        
        # Create organized folders
        folders = {
            "Contracts": self.create_document_folder(profile_id, loop_id, "Contracts"),
            "Disclosures": self.create_document_folder(profile_id, loop_id, "Disclosures"),
            "Inspections": self.create_document_folder(profile_id, loop_id, "Inspections"),
            "Financial": self.create_document_folder(profile_id, loop_id, "Financial Documents")
        }
        
        uploaded_documents = []
        
        # Upload documents to appropriate folders
        for file_path in Path(documents_folder).glob("*"):
            if file_path.is_file():
                # Determine folder based on filename
                folder_id = None
                filename_lower = file_path.name.lower()
                
                if "contract" in filename_lower or "agreement" in filename_lower:
                    folder_id = folders["Contracts"]["data"]["id"] if folders["Contracts"] else None
                elif "disclosure" in filename_lower:
                    folder_id = folders["Disclosures"]["data"]["id"] if folders["Disclosures"] else None
                elif "inspection" in filename_lower or "report" in filename_lower:
                    folder_id = folders["Inspections"]["data"]["id"] if folders["Inspections"] else None
                elif "financial" in filename_lower or "loan" in filename_lower:
                    folder_id = folders["Financial"]["data"]["id"] if folders["Financial"] else None
                
                document = self.upload_document_to_loop(
                    profile_id=profile_id,
                    loop_id=loop_id,
                    file_path=str(file_path),
                    folder_id=folder_id
                )
                
                if document:
                    uploaded_documents.append(document)
        
        return uploaded_documents

# Usage
client = DotloopClient()
doc_manager = DocumentManager(client)

# Upload all documents from a folder
documents = doc_manager.upload_transaction_documents(
    profile_id=123,
    loop_id=456,
    documents_folder="/path/to/transaction/documents"
)

print(f"Uploaded {len(documents)} documents")
```

### Document Download and Backup

```python
def download_loop_documents(profile_id: int, loop_id: int, download_folder: str):
    """Download all documents from a loop for backup."""
    
    client = DotloopClient()
    
    # Create download folder if it doesn't exist
    os.makedirs(download_folder, exist_ok=True)
    
    # Get all documents
    documents = client.document.list_documents(
        profile_id=profile_id,
        loop_id=loop_id
    )
    
    downloaded_files = []
    
    for document in documents['data']:
        try:
            # Download document
            file_content = client.document.download_document(
                profile_id=profile_id,
                loop_id=loop_id,
                document_id=document['id']
            )
            
            # Save to file
            filename = document.get('name', f"document_{document['id']}")
            file_path = os.path.join(download_folder, filename)
            
            with open(file_path, 'wb') as f:
                f.write(file_content)
            
            downloaded_files.append(file_path)
            print(f"Downloaded: {filename}")
            
        except Exception as e:
            print(f"Failed to download {document.get('name', 'unknown')}: {e}")
    
    return downloaded_files
```

## Loop Status Management

### Transaction Workflow Management

```python
from datetime import datetime, timedelta

class TransactionWorkflow:
    def __init__(self, client: DotloopClient):
        self.client = client
    
    def advance_purchase_workflow(self, profile_id: int, loop_id: int):
        """Advance a purchase transaction through its workflow stages."""
        
        # Get current loop status
        loop = self.client.loop.get_loop(profile_id, loop_id)
        current_status = loop['data']['status']
        
        print(f"Current status: {current_status}")
        
        # Define workflow progression
        workflow_stages = {
            LoopStatus.PRE_OFFER.value: LoopStatus.OFFER_SUBMITTED,
            LoopStatus.OFFER_SUBMITTED.value: LoopStatus.UNDER_CONTRACT,
            LoopStatus.UNDER_CONTRACT.value: LoopStatus.SOLD
        }
        
        next_status = workflow_stages.get(current_status)
        
        if next_status:
            # Update loop status
            updated_loop = self.client.loop.update_loop(
                profile_id=profile_id,
                loop_id=loop_id,
                status=next_status
            )
            
            print(f"Advanced to: {next_status.value}")
            
            # Perform status-specific actions
            self._handle_status_change(profile_id, loop_id, next_status)
            
            return updated_loop
        else:
            print(f"No next stage defined for status: {current_status}")
            return None
    
    def _handle_status_change(self, profile_id: int, loop_id: int, new_status: LoopStatus):
        """Handle actions when status changes."""
        
        if new_status == LoopStatus.UNDER_CONTRACT:
            # Set closing date (30 days from now)
            closing_date = datetime.now() + timedelta(days=30)
            
            self.client.loop_detail.update_loop_detail(
                profile_id=profile_id,
                loop_id=loop_id,
                closing_date=closing_date.date()
            )
            
            print(f"Set closing date: {closing_date.date()}")
            
        elif new_status == LoopStatus.SOLD:
            # Mark transaction as completed
            completion_date = datetime.now().date()
            
            self.client.loop_detail.update_loop_detail(
                profile_id=profile_id,
                loop_id=loop_id,
                completion_date=completion_date
            )
            
            print(f"Transaction completed: {completion_date}")

# Usage
client = DotloopClient()
workflow = TransactionWorkflow(client)

# Advance transaction to next stage
workflow.advance_purchase_workflow(profile_id=123, loop_id=456)
```

### Bulk Status Updates

```python
def update_multiple_loop_statuses(profile_id: int, status_updates: list):
    """Update status for multiple loops."""
    
    client = DotloopClient()
    updated_loops = []
    
    for update in status_updates:
        try:
            loop = client.loop.update_loop(
                profile_id=profile_id,
                loop_id=update["loop_id"],
                status=update["new_status"]
            )
            
            updated_loops.append(loop)
            print(f"Updated loop {update['loop_id']} to {update['new_status']}")
            
        except Exception as e:
            print(f"Failed to update loop {update['loop_id']}: {e}")
    
    return updated_loops

# Example: Mark multiple transactions as sold
status_updates = [
    {"loop_id": 123, "new_status": LoopStatus.SOLD},
    {"loop_id": 124, "new_status": LoopStatus.SOLD},
    {"loop_id": 125, "new_status": LoopStatus.UNDER_CONTRACT}
]

updated = update_multiple_loop_statuses(
    profile_id=456,
    status_updates=status_updates
)
```

## Bulk Operations

### Batch Contact Import

```python
import csv

def import_contacts_from_csv(csv_file_path: str):
    """Import contacts from a CSV file."""
    
    client = DotloopClient()
    imported_contacts = []
    failed_imports = []
    
    with open(csv_file_path, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        
        for row in reader:
            try:
                contact = client.contact.create_contact(
                    first_name=row.get('first_name', ''),
                    last_name=row.get('last_name', ''),
                    email=row.get('email', ''),
                    phone=row.get('phone', ''),
                    company=row.get('company', ''),
                    address=row.get('address', ''),
                    city=row.get('city', ''),
                    state=row.get('state', ''),
                    zip_code=row.get('zip_code', '')
                )
                
                imported_contacts.append(contact)
                print(f"Imported: {row.get('first_name')} {row.get('last_name')}")
                
            except Exception as e:
                failed_imports.append({
                    'row': row,
                    'error': str(e)
                })
                print(f"Failed to import {row.get('first_name')} {row.get('last_name')}: {e}")
    
    print(f"Successfully imported: {len(imported_contacts)}")
    print(f"Failed imports: {len(failed_imports)}")
    
    return imported_contacts, failed_imports

# Usage
imported, failed = import_contacts_from_csv('contacts.csv')
```

### Loop Reporting

```python
def generate_loop_report(profile_id: int, start_date: str = None, end_date: str = None):
    """Generate a comprehensive report of loops."""
    
    client = DotloopClient()
    
    # Get all loops
    loops = client.loop.list_loops(
        profile_id=profile_id,
        batch_size=100,
        sort="updated:desc"
    )
    
    report_data = []
    
    for loop in loops['data']:
        try:
            # Get detailed information
            details = client.loop_detail.get_loop_detail(
                profile_id=profile_id,
                loop_id=loop['id']
            )
            
            # Get participants
            participants = client.participant.list_participants(
                profile_id=profile_id,
                loop_id=loop['id']
            )
            
            # Get documents count
            documents = client.document.list_documents(
                profile_id=profile_id,
                loop_id=loop['id']
            )
            
            loop_report = {
                'loop_id': loop['id'],
                'name': loop['name'],
                'status': loop['status'],
                'transaction_type': loop.get('transactionType'),
                'created_date': loop.get('created'),
                'updated_date': loop.get('updated'),
                'participant_count': len(participants['data']),
                'document_count': len(documents['data']),
                'purchase_price': details['data'].get('purchasePrice'),
                'closing_date': details['data'].get('closingDate'),
                'property_address': f"{details['data'].get('streetNumber', '')} {details['data'].get('streetName', '')}".strip()
            }
            
            report_data.append(loop_report)
            
        except Exception as e:
            print(f"Error processing loop {loop['id']}: {e}")
    
    return report_data

# Generate and save report
report = generate_loop_report(profile_id=123)

# Save to CSV
import csv

with open('loop_report.csv', 'w', newline='') as csvfile:
    if report:
        fieldnames = report[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(report)

print(f"Generated report with {len(report)} loops")
```

## Webhook Integration

### Webhook Event Handler

```python
from flask import Flask, request, jsonify
import hmac
import hashlib

app = Flask(__name__)

class WebhookHandler:
    def __init__(self, client: DotloopClient, webhook_secret: str):
        self.client = client
        self.webhook_secret = webhook_secret
    
    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """Verify webhook signature for security."""
        expected_signature = hmac.new(
            self.webhook_secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(f"sha256={expected_signature}", signature)
    
    def handle_loop_created(self, event_data: dict):
        """Handle loop created event."""
        loop_id = event_data['data']['id']
        profile_id = event_data['data']['profileId']
        
        print(f"New loop created: {loop_id}")
        
        # Add default participants or perform setup tasks
        # Example: Add company attorney to all new loops
        try:
            self.client.participant.add_participant(
                profile_id=profile_id,
                loop_id=loop_id,
                full_name="Company Attorney",
                email="attorney@company.com",
                role=ParticipantRole.ATTORNEY
            )
            print(f"Added attorney to loop {loop_id}")
        except Exception as e:
            print(f"Failed to add attorney: {e}")
    
    def handle_document_uploaded(self, event_data: dict):
        """Handle document uploaded event."""
        document_id = event_data['data']['id']
        loop_id = event_data['data']['loopId']
        
        print(f"Document uploaded: {document_id} to loop {loop_id}")
        
        # Perform document processing or notifications
        # Example: Send notification to participants
    
    def process_webhook_event(self, event_type: str, event_data: dict):
        """Process webhook event based on type."""
        
        handlers = {
            'loop.created': self.handle_loop_created,
            'document.uploaded': self.handle_document_uploaded,
            # Add more handlers as needed
        }
        
        handler = handlers.get(event_type)
        if handler:
            handler(event_data)
        else:
            print(f"No handler for event type: {event_type}")

# Initialize webhook handler
client = DotloopClient()
webhook_handler = WebhookHandler(client, "your_webhook_secret")

@app.route('/webhook', methods=['POST'])
def handle_webhook():
    """Handle incoming webhook from Dotloop."""
    
    # Verify signature
    signature = request.headers.get('X-Dotloop-Signature')
    if not webhook_handler.verify_webhook_signature(request.data, signature):
        return jsonify({'error': 'Invalid signature'}), 401
    
    # Process event
    event_data = request.json
    event_type = event_data.get('type')
    
    try:
        webhook_handler.process_webhook_event(event_type, event_data)
        return jsonify({'status': 'success'}), 200
    except Exception as e:
        print(f"Webhook processing error: {e}")
        return jsonify({'error': 'Processing failed'}), 500

if __name__ == '__main__':
    app.run(debug=True)
```

### Setting Up Webhook Subscriptions

```python
def setup_webhook_subscriptions():
    """Set up webhook subscriptions for important events."""
    
    client = DotloopClient()
    
    # Subscribe to loop events
    loop_subscription = client.webhook.create_subscription(
        url="https://myapp.com/webhook",
        events=[
            WebhookEventType.LOOP_CREATED,
            WebhookEventType.LOOP_UPDATED,
            WebhookEventType.LOOP_DELETED
        ]
    )
    
    # Subscribe to document events
    document_subscription = client.webhook.create_subscription(
        url="https://myapp.com/webhook",
        events=[
            WebhookEventType.DOCUMENT_UPLOADED,
            WebhookEventType.DOCUMENT_UPDATED,
            WebhookEventType.DOCUMENT_DELETED
        ]
    )
    
    print(f"Created loop subscription: {loop_subscription['data']['id']}")
    print(f"Created document subscription: {document_subscription['data']['id']}")
    
    return [loop_subscription, document_subscription]

# Set up subscriptions
subscriptions = setup_webhook_subscriptions()
```

## Profile and Team Management

### Multi-Profile Operations

```python
def manage_multiple_profiles():
    """Manage operations across multiple profiles."""
    
    client = DotloopClient()
    
    # Get all profiles
    profiles = client.profile.list_profiles()
    
    profile_summary = []
    
    for profile in profiles['data']:
        profile_id = profile['id']
        
        # Get loops for each profile
        loops = client.loop.list_loops(
            profile_id=profile_id,
            batch_size=100
        )
        
        # Count loops by status
        status_counts = {}
        for loop in loops['data']:
            status = loop['status']
            status_counts[status] = status_counts.get(status, 0) + 1
        
        profile_info = {
            'profile_id': profile_id,
            'name': profile['name'],
            'type': profile.get('type'),
            'total_loops': len(loops['data']),
            'status_breakdown': status_counts
        }
        
        profile_summary.append(profile_info)
        print(f"Profile: {profile['name']} - {len(loops['data'])} loops")
    
    return profile_summary

# Generate profile summary
summary = manage_multiple_profiles()
```

These examples provide a solid foundation for building real estate applications with the Dotloop API. Each use case can be adapted and extended based on your specific business requirements.

## Related Documentation

- [API Reference](../api-reference/client.md)
- [Error Handling](error-handling.md)
- [Best Practices](best-practices.md)
- [Real Estate Workflows](workflows.md) 