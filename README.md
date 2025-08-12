## Tools & Patterns for Intelligent Document Processing (IDP)

This repository demonstrates three different approaches to Intelligent Document Processing (IDP) using AWS services and vision LLMs. Each approach is implemented in a separate Jupyter notebook, showcasing different techniques for extracting structured data from documents. A bonus notebook shows how to get started with common libraries for structured output generation (Strands Agents, Instructor, PydanticAI, Langchain).

## Repository Structure

```
├── bda_schemas/
│   ├── accident_report.json     # BDA blueprint schema for accident reports
│   └── invoice.json             # BDA blueprint schema for invoices
├── prompts/
│   ├── accident_report_system_prompt.txt  # System prompt for accident reports
│   └── invoice_extraction_system_prompt.txt  # System prompt for invoices
├── pydantic_models/
│   ├── accident_report.py       # Pydantic model for accident reports
│   └── invoice.py               # Pydantic model for invoices
├── sample-files/
│   ├── accident_report.png      # European accident report form
│   ├── insurance_invoice.png    # Medical insurance invoice
│   └── sample-invoice.pdf       # Sample PDF invoice
├── 01-analyze-extract-with-textract.ipynb     # Approach 1: Amazon Textract
├── 02-analyze-extract-with-bda.ipynb  # Approach 2: Amazon Bedrock Data Automation
├── 03-analyze-extract-with-vision-llms.ipynb           # Approach 3: Vision LLMs
├── 04-bonus-structured-output-with-common-libraries.ipynb           # Bonus: Structured output with common libraries
├── requirements.txt             # Python dependencies
└── README.md
```

## Approaches

### 1. Amazon Textract ([`01-analyze-extract-with-textract.ipynb`](01-analyze-extract-with-textract.ipynb))

Uses [Amazon Textract's](https://aws.amazon.com/textract/) OCR capabilities to automatically extract printed text, handwriting, layout elements, and data from documents.

**Key Features**:

- Document Analysis APIs that extract layout, forms, and tables from documents with a standardized output structure
- Custom entity extraction with Queries and Custom Queries
- Specialized Domain APIs like the Analyze Expense API, Analyze ID API or Analyze Lending API, which are pre-trained for specific document types

### 2. Amazon Bedrock Data Automation ([`02-analyze-extract-with-bda.ipynb`](02-analyze-extract-with-bda.ipynb))

Leverages [Amazon Bedrock Data Automation](https://aws.amazon.com/bedrock/bda/) with custom blueprints for structured data extraction.

**Key Features**:

- Managed service with built-in optimization
- Custom schema definition through blueprints

### 3. Vision LLM Approach ([`03-analyze-extract-with-vision-llms.ipynb`](03-analyze-extract-with-vision-llms.ipynb))

Uses vision LLMs to process both text and image data from documents.

**Key Features**:

- Combines text extraction and visual analysis
- Uses tool-use and Pydantic models for structured output
- Handles complex document layouts through visual understanding

## Sample Documents

The repository includes three sample documents to test each approach:

1. **sample-invoice.pdf**: Standard invoice format for testing basic extraction
1. **insurance_invoice.png**: Medical insurance invoice with complex layout
1. **accident_report.png**: European accident report form with handwritten elements

## Prerequisites

- An [AWS Account](https://aws.amazon.com/free/?trk=2af10798-ef42-4f17-9c3b-3ea26b3c37db&sc_channel=el)
- AWS credentials configured with permissions to access Amazon Bedrock
- [Model access enabled](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access-modify.html?trk=2af10798-ef42-4f17-9c3b-3ea26b3c37db&sc_channel=el) for Nova Pro and Claude 3.7 in Amazon Bedrock
- Python 3.8+
- Jupyter Notebook environment
- Required Python packages (see individual notebooks for specific requirements)

## Getting Started

1. Clone this repository
1. Set up your AWS credentials (`AWS_PROFILE=default`)
1. Install required dependencies for each notebook
1. Run the notebooks in order to compare approaches

## Security

See [CONTRIBUTING](CONTRIBUTING.md#security-issue-notifications) for more information.

## License

This library is licensed under the MIT-0 License. See the LICENSE file.

## Contributors
### Authors
- [Katja Philipp](https://github.com/ktj-ph)
- [Jérôme Van Der Linden](https://github.com/jeromevdl)
### Supporters
- [Arlind Nocaj](https://github.com/ArlindNocaj)
- [Rui Cardoso](https://github.com/rmncardoso)


