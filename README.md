# 📄✨ AI-Powered Invoice Parser

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25%2B-red.svg)](https://streamlit.io)
[![Google Cloud](https://img.shields.io/badge/Google_Cloud-Document_AI-4285F4.svg)](https://cloud.google.com/document-ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent Streamlit web application that uses **Google Cloud's Document AI** to parse invoices from PDF or image files. It extracts key information, displays it in a clean and modern interface, and provides the full OCR text.

---

## ✨ Key Features

-   **Multi-Format Upload**: Accepts both **PDF** and image formats (**PNG, JPG, JPEG**).
-   **Intelligent Parsing**: Leverages Google's pre-trained **Invoice Parser** to accurately extract structured data.
-   **Intuitive UI**: A clean, modern, and user-friendly interface built with Streamlit.
-   **Key Information at a Glance**: Displays the most critical invoice data—like supplier, total amount, and dates—in prominent metric cards.
-   **Detailed Breakdown**: Provides a comprehensive table of all extracted fields, complete with confidence scores.
-   **Full Text Access**: Includes a collapsible section to view the complete, raw OCR text from the document.
-   **Public Sharing**: Easily shareable as a public web app using `ngrok`.

---

## 🚀 Live Demo

Here’s a look at the application in action. The UI is designed to be simple, clean, and efficient.

![Application Lookout](images/lookout.png)

---

## 📝 Example Usage

You can upload an invoice file, like this example, and the application will process it instantly.

**Example Input (`example_invoice.png`):**
![Example Invoice](images/example_invoice.png)

### Extracted Output

The AI successfully parses the document and presents the key-value pairs in a structured table, along with the full OCR text.

#### **Parsed Key-Value Pairs**

| Field              | Value                                        | Confidence |
| :----------------- | :------------------------------------------- | :--------- |
| invoice_date       | 12/9/2019                                    | 98.9%      |
| total_amount       | 971.56                                       | 97.7%      |
| net_amount         | 950.00                                       | 96.6%      |
| due_date           | 1/8/2020                                     | 96.0%      |
| total_tax_amount   | 345.00                                       | 87.2%      |
| currency           | $                                            | 75.0%      |
| invoice_id         | [123456                                      | 69.8%      |
| supplier_phone     | [000-000-0000]                               | 68.6%      |
| invoice_type       |                                              | 62.7%      |
| supplier_name      | Company Name                                 | 60.7%      |
| supplier_website   | somedomain.com                               | 51.9%      |
| supplier_address   | [Street Address]<br/>[City, ST ZIP]           | 15.6%      |
| line_item          | [Service Fee]<br/>[Labor: 5 hours at $75/hr]<br/>[Parts] 230.00 375.00 345.00 | 100.0%     |

#### **Full OCR Text**
```text
INVOICE
Company Name
[Street Address]
[City, ST ZIP]
Phone: [000-000-0000]
Fax: [000-000-0000]
Website: somedomain.com
DATE

...
...

Thank You For Your Business!
https://www.vertex42.com/ExcelTemplates/excel-invoice-template.html
Invoice Template 2010-2019 by Vertex42.com
```

---

## 🛠️ Tech Stack

-   **Backend**: Python
-   **Web Framework**: Streamlit
-   **Cloud Service**: Google Cloud Document AI
-   **Data Handling**: Pandas

---

## ⚙️ Setup and Installation

Follow these steps to get the application running locally.

### Prerequisites

-   Python 3.9+
-   A Google Cloud Platform (GCP) project with **billing enabled**.
-   The **Document AI API** enabled in your GCP project.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd <repository-directory>
```

### 2. Configure Google Cloud

#### A. Find Your Project ID
1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Your **Project ID** is visible on the dashboard in the **Project info** card.

#### B. Create a Document AI Processor
1.  Navigate to the [Document AI Processor Library](https://console.cloud.google.com/ai/document-ai/processor-library).
2.  Use the search bar to find and select **"Invoice Parser"**.
3.  Click **"Create Processor"**.
4.  Give your processor a descriptive name (e.g., `my-invoice-parser`) and choose a region (the application is pre-configured for `us`).
5.  Click **"Create"**.
6.  After creation, you will be on the processor's page. The **Processor ID** will be listed in the "Processor details" section.

### 3. Update the Application Configuration

Open `app.py` and replace the placeholder values with your actual `PROJECT_ID` and `PROCESSOR_ID`:

```python
# app.py

PROJECT_ID = "your-gcp-project-id"      # <-- Paste your Project ID here
PROCESSOR_ID = "your-processor-id"    # <-- Paste your Processor ID here
```

### 4. Install Dependencies

Install the required Python packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 5. Run the Application

Start the Streamlit server.

```bash
streamlit run app.py
```

The application should now be running on `http://localhost:8501`.

---

## 🌐 Making It Public with ngrok (Optional)

To share your local app, you can use `ngrok` to create a secure public URL.

1.  **Start the Streamlit App on a Specific Port:**

    ```bash
    streamlit run app.py --server.port 8502
    ```

2.  **Expose the Port with ngrok:**

    ```bash
    ngrok http 8502
    ```

`ngrok` will provide a public URL that you can share with anyone. 