import streamlit as st
import pandas as pd
from google.api_core.client_options import ClientOptions
from google.cloud import documentai

st.set_page_config(layout="wide", page_title="Invoice Parser AI")

PROJECT_ID = "<input>"
LOCATION = "us"
PROCESSOR_ID = "<input>"


@st.cache_data
def process_document(
    project_id: str,
    location: str,
    processor_id: str,
    file_content: bytes,
    mime_type: str,
) -> documentai.Document:
    """
    Processes a document using the Document AI API.
    Caches the result to avoid reprocessing the same file.
    """
    opts = ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")
    client = documentai.DocumentProcessorServiceClient(client_options=opts)
    name = client.processor_path(project_id, location, processor_id)
    raw_document = documentai.RawDocument(content=file_content, mime_type=mime_type)
    request = documentai.ProcessRequest(name=name, raw_document=raw_document)

    result = client.process_document(request=request)
    return result.document


def get_entity_value(entities, entity_type):
    """Helper function to find a specific entity and return its value and confidence."""
    for entity in entities:
        if entity.type_ == entity_type:
            return entity.mention_text, f"{entity.confidence:.0%}"
    return "N/A", "N/A"


st.title("📄✨ Invoice Parser AI")
st.markdown("### Upload an invoice PDF or image and let AI extract the details for you.")

uploaded_file = st.file_uploader(
    "Drag and drop your invoice here",
    type=["pdf", "png", "jpg", "jpeg"],
    label_visibility="collapsed",
)

if uploaded_file is not None:
    file_bytes = uploaded_file.getvalue()
    mime_type = uploaded_file.type

    try:
        with st.spinner("🧠 AI is analyzing your document... please wait."):
            document = process_document(
                project_id=PROJECT_ID,
                location=LOCATION,
                processor_id=PROCESSOR_ID,
                file_content=file_bytes,
                mime_type=mime_type,
            )

        st.success("✅ Document successfully parsed!")

        st.markdown("---")
        st.header("Key Information")

        entities = document.entities

        # Extract key information using the helper function
        supplier, supplier_conf = get_entity_value(entities, "supplier_name")
        invoice_date, date_conf = get_entity_value(entities, "invoice_date")
        total_amount, total_conf = get_entity_value(entities, "total_amount")
        due_date, due_date_conf = get_entity_value(entities, "due_date")

        # Display key information in metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Supplier", supplier, help=f"Confidence: {supplier_conf}")
        col2.metric("Total Amount", total_amount, help=f"Confidence: {total_conf}")
        col3.metric("Invoice Date", invoice_date, help=f"Confidence: {date_conf}")

        with st.expander("📂 See all extracted details"):
            if entities:
                entity_data = [
                    {
                        "Field": entity.type_,
                        "Value": entity.mention_text,
                        "Confidence": f"{entity.confidence:.1%}",
                    }
                    for entity in entities
                ]
                df = pd.DataFrame(entity_data)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No specific entities were found in the document.")

        with st.expander("📄 View full extracted text (OCR)"):
            st.text_area(
                "Full Text",
                document.text,
                height=400,
                label_visibility="collapsed",
            )

    except Exception as e:
        st.error(f"An error occurred: {e}")
        st.error(
            "Please ensure billing is enabled for your Google Cloud project and the Document AI API is active."
        )

else:
    st.info("Upload a PDF or an image of your invoice to get started.")