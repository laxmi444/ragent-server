SELECT * FROM vector_search_document_chunks(
  query_embedding := (SELECT embedding FROM document_chunks LIMIT 1),
  filter_document_ids := ARRAY(SELECT id FROM project_documents WHERE project_id = '9ef8a1e8-aade-4613-a202-51334fcab4a5'),
  match_threshold := 0.1,
  chunks_per_search := 5
);
