# SupplierRobo – Supply Chain Management Assistant

## Project Overview

SupplierRobo is an AI-powered Supply Chain Management Assistant built using Retrieval-Augmented Generation (RAG). It helps users retrieve and understand supplier information, product details, procurement activities, purchase orders, shipping costs, and delivery performance through natural language queries.

The chatbot uses supplier-level documents generated through Python preprocessing and a Dify Knowledge Base to provide relevant, context-aware answers.

## Public Chatbot

[Chat with SupplierRobo](https://udify.app/agent/UsLvAgpTq6RAQSog)

## Technology Stack

- **LLM:** Google Gemini 3.5 Flash-Lite
- **Embedding Model:** Configured embedding provider in Dify
- **Vector Database:** Pinecone
- **LLM Orchestration:** Dify
- **Programming Language:** Python
- **Data Processing:** Pandas
- **Architecture:** Retrieval-Augmented Generation (RAG)

## Key Features

- **Supplier Information Retrieval:** Retrieve supplier names, countries, manufacturing locations, and fulfillment information.
- **Product Analysis:** Explore product groups, product descriptions, brands, and product pricing.
- **Procurement Analysis:** Retrieve purchase order counts, order quantities, and total order values.
- **Shipping Analysis:** Understand shipment modes, freight costs, insurance costs, and shipping-related information.
- **Delivery Performance:** Analyze scheduled and actual delivery dates, delivery delays, and on-time delivery rates.
- **Supplier Comparison:** Compare available supplier information and performance metrics.
- **Natural Language Interaction:** Ask supply chain-related questions in simple English.

## Dataset

The project uses a supply chain purchase-order dataset containing supplier and transaction-level information.

Important dataset attributes include:

- Supplier/Vendor
- Country
- Product Group
- Product Description
- Brand
- Purchase Order Number
- Line Item Quantity
- Line Item Value
- Pack Price
- Unit Price
- Shipment Mode
- Freight Cost
- Manufacturing Site
- Scheduled Delivery Date
- Delivered to Client Date
- Line Item Insurance Cost

## Data Preprocessing

The original dataset contains multiple purchase-order records for the same supplier.

To improve supplier-level information retrieval, a Python preprocessing script was developed using Pandas.

The preprocessing workflow:

1. Loads the original CSV dataset.
2. Cleans and standardizes column names.
3. Converts numerical fields into appropriate numeric formats.
4. Processes delivery-related date columns.
5. Groups purchase-order records by supplier/vendor.
6. Calculates supplier-level metrics, including total order quantities, order values, freight costs, and delivery performance.
7. Generates consolidated supplier profiles.

### Supporting Files

**script.py**

Python script responsible for processing the purchase-order dataset and generating supplier-level documents.

**supplier_profiles.txt**

Generated text file containing consolidated supplier profiles and aggregated procurement, product, shipping, and delivery information.

## RAG Architecture

The chatbot follows a Retrieval-Augmented Generation architecture.

### Workflow

1. **Dataset Ingestion:** Load the supply chain dataset using Pandas.
2. **Data Preprocessing:** Aggregate purchase-order records into supplier-level profiles.
3. **Document Generation:** Generate `supplier_profiles.txt`.
4. **Knowledge Indexing:** Upload supplier profiles to the Dify Knowledge Base.
5. **Embedding Generation:** Convert documents into vector representations using the configured embedding model.
6. **Vector Storage:** Store document vectors in Pinecone.
7. **Similarity Search:** Retrieve relevant supplier information based on user questions.
8. **Response Generation:** Gemini generates answers using the retrieved context.

## Sample Questions

1. Which products does a particular supplier provide?
2. What is the total order value of a supplier?
3. Which countries do the suppliers belong to?
4. What is the average freight cost of a supplier?
5. Which shipment modes are available?
6. What is the on-time delivery rate of a supplier?
7. Which suppliers have the highest order values?
8. Compare suppliers based on their delivery performance.

## Future Improvements

1. Optimize document chunking and retrieval parameters.
2. Integrate SQL or Python analytics for accurate dataset-wide aggregations.
3. Improve metadata-based supplier retrieval.
4. Enhance supplier comparison and ranking capabilities.
5. Expand testing with additional validation questions.
6. Improve response accuracy and retrieval efficiency.

## Conclusion

SupplierRobo demonstrates how Generative AI and Retrieval-Augmented Generation can be applied to supply chain management. By combining Python-based data preprocessing, vector search, Pinecone, and Gemini through Dify, the chatbot provides an interactive way to explore supplier, procurement, shipping, and delivery information.
