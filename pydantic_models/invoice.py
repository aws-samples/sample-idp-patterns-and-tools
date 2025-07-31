# Define Pydantic models for structured invoice data
from pydantic import BaseModel
from datetime import date
from typing import List


class Product(BaseModel):
    """Represents a product or service on an invoice."""

    name: str  # Product name or description
    price: float  # Unit price of the product


class InvoiceItem(BaseModel):
    """Represents a line item on an invoice."""

    product: Product  # Product details
    quantity: int  # Number of units

    @property
    def total_price(self) -> float:
        """Calculate total price for this line item."""
        return self.product.price * self.quantity


class Invoice(BaseModel):
    """Complete invoice structure with all relevant information."""

    customer_name: str  # Bill-to customer name
    company_name: str  # Vendor/issuing company name
    invoice_date: date  # Date the invoice was issued
    invoice_number: str  # Unique invoice identifier
    total: float  # Total amount due
    items: List[InvoiceItem]  # List of line items