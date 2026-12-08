import fitz # PyMuPDF
import os

class PDFRAGTool:
    """
    Agentic RAG Tool for reading PDF financial statements and annual reports.
    Extracts text chunks along with exact page numbers for auditability and citations.
    """
    def __init__(self, pdf_directory="2_data/raw"):
        self.pdf_directory = pdf_directory
        self.index = [] # stores {"document": ..., "page": ..., "text": ...}
        self.build_index()

    def build_index(self):
        """Indexes all PDF documents in the specified directory page by page."""
        if not os.path.exists(self.pdf_directory):
            return
            
        for filename in os.listdir(self.pdf_directory):
            if filename.lower().endswith(".pdf"):
                file_path = os.path.join(self.pdf_directory, filename)
                try:
                    doc = fitz.open(file_path)
                    for page_num in range(len(doc)):
                        page = doc[page_num]
                        text = page.get_text()
                        self.index.append({
                            "document": filename,
                            "page": page_num + 1,
                            "text": text
                        })
                    doc.close()
                except Exception as e:
                    print(f"Error reading {filename}: {e}")

    def search(self, query, top_k=3):
        """
        Searches the indexed PDF pages for query keywords and returns snippets
        with exact document name and page number citations.
        """
        query_lower = query.lower()
        results = []
        
        for item in self.index:
            text_lower = item["text"].lower()
            if query_lower in text_lower:
                # Simple keyword matching score (count of occurrences)
                score = text_lower.count(query_lower)
                results.append({
                    "document": item["document"],
                    "page": item["page"],
                    "snippet": item["text"].strip().replace("\n", " ")[:300] + "...",
                    "relevance_score": score
                })
                
        # Sort by relevance score descending
        results.sort(key=lambda x: x["relevance_score"], reverse=True)
        return results[:top_k]

if __name__ == "__main__":
    rag = PDFRAGTool()
    search_results = rag.search("contingent liabilities")
    print("RAG Search Results:")
    print(import_json_str := str(search_results))
