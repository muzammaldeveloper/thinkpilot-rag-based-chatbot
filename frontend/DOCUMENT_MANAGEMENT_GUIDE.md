# Document Management Features

## Overview
The RAG Chatbot now includes comprehensive document management capabilities that allow you to:
- View all documents stored in the vector database
- Delete specific documents from the vector database
- Filter chat responses to only use selected documents

## New Features

### 1. Document Manager (Ingest Page)
Located at the top of the Ingest page, the Document Manager displays all documents currently in your vector database.

**Features:**
- **Document List**: Shows all ingested documents with their source names
- **Source Type Icons**: Visual indicators for file types (PDF, web, YouTube, etc.)
- **Chunk Count**: Displays how many chunks each document was split into
- **Delete Functionality**: Remove documents from the vector database with confirmation
- **Auto-Refresh**: List automatically refreshes after deletion
- **Error Handling**: Displays errors with retry options

**Usage:**
1. Navigate to the Ingest page
2. View the "Document Management" section at the top
3. Click the trash icon next to any document to delete it
4. Confirm the deletion in the dialog
5. The document will be removed from the vector database

### 2. Document Selector (Chat Page)
Located above the chat messages, the Document Selector allows you to filter responses by specific documents.

**Features:**
- **Collapsible Interface**: Expand/collapse to save screen space
- **Multi-Select**: Choose multiple documents to filter by
- **Select All/Clear All**: Quick controls for bulk selection
- **Visual Feedback**: Selected documents are highlighted
- **Chunk Count Display**: Shows how many chunks each document contains
- **Selection Counter**: Displays how many documents are currently selected

**Usage:**
1. Navigate to the Chat page
2. Click on the "Filter by Documents" section to expand it
3. Select the documents you want to query
4. Ask your question - responses will only use the selected documents
5. Leave all unchecked to query all documents (default behavior)

**Example Workflows:**

*Compare information across specific sources:*
1. Select "Annual Report 2023" and "Q4 Earnings Call"
2. Ask: "What were the key financial highlights?"
3. Response will only use these two documents

*Focus on a single document:*
1. Select only "Product Manual v2.pdf"
2. Ask: "How do I configure the settings?"
3. Response will only reference the selected manual

## API Integration

### New Endpoints Used

**GET /api/ingest/documents**
- Returns all documents in the vector database
- Response includes: source name, source type, chunk count, document IDs
- Used by both DocumentManager and DocumentSelector

**DELETE /api/ingest/documents**
- Deletes a specific document by source name
- Parameters: `source` (string) - the exact source name to delete
- Returns: Success/failure status and number of chunks deleted

**Updated Chat Endpoints**
- POST /api/chat/ask
- POST /api/chat/search
- Both now accept optional `sources` array parameter
- When provided, only retrieves context from specified documents

### Service Layer Functions

**getAllDocuments()**
```typescript
const documents = await getAllDocuments();
// Returns: BackendDocument[]
// Each document has: {source, source_type, chunk_count, doc_ids}
```

**deleteDocument(source: string)**
```typescript
const result = await deleteDocument('my-document.pdf');
// Returns: {success: boolean, message: string, chunks_deleted?: number}
```

**generateRAGResponse(query, documents, messages, filterSources?)**
```typescript
const response = await generateRAGResponse(
  "What is the main topic?",
  documents,
  messages,
  ["document1.pdf", "document2.pdf"]  // Optional: filter by these sources
);
// Returns: {answer: string, sources: Array}
```

## Components

### DocumentManager.tsx
- **Location**: `components/DocumentManager.tsx`
- **Props**: None (self-contained)
- **State Management**: Internal state for documents, loading, errors
- **Auto-Refresh**: Reloads document list after deletion

### DocumentSelector.tsx
- **Location**: `components/DocumentSelector.tsx`
- **Props**:
  - `selectedSources: string[]` - Currently selected document sources
  - `onSelectionChange: (sources: string[]) => void` - Callback when selection changes
- **State Management**: Receives state from parent (Chat component)
- **Collapsible**: Uses internal state to manage expand/collapse

## Integration Points

### Chat.tsx Updates
1. Added `selectedSources` state variable
2. Integrated DocumentSelector component above messages
3. Pass `selectedSources` to `generateRAGResponse` as filter parameter
4. Layout adjusted to accommodate document filter section

### Ingest.tsx Updates
1. Added DocumentManager component at the top
2. Displays all documents before the upload/ingest forms
3. Users can manage documents before adding new ones

## User Experience Flow

### Workflow 1: Managing Documents
1. User uploads multiple documents via Ingest page
2. Scroll to Document Management section
3. View all ingested documents with chunk counts
4. Delete outdated or incorrect documents
5. System automatically removes from vector database

### Workflow 2: Targeted Querying
1. User navigates to Chat page
2. Expands Document Selector
3. Selects specific documents of interest
4. Asks question
5. Receives answer using only selected documents
6. Clears selection to query all documents again

## Technical Details

### State Management
- **Chat Page**: 
  - `selectedSources: string[]` - tracks which documents are selected
  - Passed down to DocumentSelector
  - Passed to generateRAGResponse for filtering

- **DocumentManager**: 
  - Internal state for documents list
  - Handles loading and error states
  - Triggers refresh after operations

### API Communication
- All API calls use the existing `geminiService.ts` layer
- Comprehensive error handling with user-friendly messages
- Loading states for better UX
- Automatic retries on failure

### Performance Considerations
- Document list cached until refresh needed
- Lazy loading of document selector (collapses by default)
- Efficient filtering on backend (ChromaDB level)
- Minimal re-renders with proper state management

## Best Practices

1. **Delete Unused Documents**: Keep your vector database clean by removing outdated documents
2. **Use Filtering for Specific Queries**: When you know which document contains the answer, filter to reduce noise
3. **Monitor Chunk Counts**: Large chunk counts may indicate the document was very large
4. **Verify Before Deleting**: The confirmation dialog helps prevent accidental deletions

## Troubleshooting

**Document list not loading:**
- Ensure backend is running on http://localhost:5000
- Check browser console for API errors
- Verify GET /api/ingest/documents endpoint is accessible

**Deletion not working:**
- Verify the exact source name matches
- Check backend logs for ChromaDB errors
- Ensure document exists in the database

**Filtering not affecting results:**
- Verify documents are actually selected (highlighted in UI)
- Check network tab to confirm `sources` array is sent to API
- Ensure selected documents contain relevant content

**Empty document list:**
- Upload documents first via Ingest page
- Wait for upload to complete (check for success messages)
- Refresh the Document Manager

## Future Enhancements

Potential improvements for document management:
- Bulk delete operations
- Document preview/content inspection
- Metadata editing (rename, tag, categorize)
- Usage statistics (query frequency per document)
- Export/import document collections
- Document versioning
