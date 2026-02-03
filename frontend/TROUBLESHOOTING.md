# 🔧 Troubleshooting Upload Issues

## Problem: Images and Documents Aren't Uploading

This guide will help you diagnose and fix upload issues.

## Quick Diagnostics

### Step 1: Check Backend Status

**Option A: In the App**
1. Go to the **Ingest** tab
2. Look for the status indicator at the top:
   - ✅ Green dot = Backend is online (good!)
   - 🔴 Red dot = Backend is offline (needs fixing)

**Option B: Use Test Tool**
1. Open `test-backend.html` in your browser
2. Click "Run All Tests"
3. Check the results

**Option C: Manual Check**
Open this URL in your browser: http://localhost:5000/health

Expected response:
```json
{
  "success": true,
  "status": "healthy",
  "message": "Application is running"
}
```

### Step 2: Check Browser Console

1. Open Developer Tools (F12)
2. Go to "Console" tab
3. Try uploading a file
4. Look for error messages (they will be red)

**Common Console Errors:**

#### Error: "Failed to fetch" or "TypeError: Failed to fetch"
**Cause**: Backend is not running  
**Solution**: 
```bash
# Navigate to backend directory
cd /path/to/backend

# Start the backend
python app.py
```

#### Error: "CORS policy blocked the request"
**Cause**: Backend CORS not configured  
**Solution**: Ensure backend has CORS enabled for `http://localhost:5173`

#### Error: "HTTP 413: Payload Too Large"
**Cause**: File exceeds 16MB  
**Solution**: Compress file or split into smaller parts

#### Error: "HTTP 400: File type not allowed"
**Cause**: Unsupported file format  
**Solution**: Use only: PDF, TXT, JPEG, PNG, GIF, TIFF, BMP

## Common Issues & Solutions

### ❌ Issue 1: Backend Not Running

**Symptoms:**
- Red backend status indicator
- Error: "Cannot connect to backend server"
- Console error: "Failed to fetch"

**Solution:**
```bash
# 1. Navigate to your backend directory
cd /path/to/rag-chatbot-backend

# 2. Activate virtual environment (if using one)
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 3. Start the backend
python app.py

# 4. Wait for this message:
# * Running on http://127.0.0.1:5000
```

**Verify it's running:**
```bash
curl http://localhost:5000/health
```

### ❌ Issue 2: Wrong Backend URL

**Symptoms:**
- Backend is running but app can't connect
- Different port or host

**Solution:**
1. Check what port your backend is running on
2. Edit `services/geminiService.ts`:
```typescript
// Change this line to match your backend URL
const API_BASE_URL = 'http://localhost:5000';  // Update if different
```

### ❌ Issue 3: File Too Large

**Symptoms:**
- Upload starts but fails
- Error: "File size exceeds maximum limit"

**Solution:**
- Backend limit: **16MB per file**
- Compress PDFs using online tools
- Split large files into smaller parts
- Use lower resolution for images

### ❌ Issue 4: Unsupported File Type

**Symptoms:**
- Error: "File type not allowed"

**Supported File Types:**
- **Documents**: `.pdf`, `.txt`
- **Images**: `.jpeg`, `.jpg`, `.png`, `.gif`, `.tiff`, `.bmp`

**Not Supported:**
- Word documents (`.doc`, `.docx`)
- Excel files (`.xls`, `.xlsx`)
- PowerPoint (`.ppt`, `.pptx`)
- Code files (`.js`, `.py`, etc.)

**Workaround**: Convert unsupported files to PDF or TXT

### ❌ Issue 5: CORS Errors

**Symptoms:**
- Console error: "blocked by CORS policy"
- Backend is running but requests fail

**Solution:**

Check backend has CORS enabled. In your Flask app:

```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

Or for specific origin:
```python
CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})
```

### ❌ Issue 6: Image OCR Not Working

**Symptoms:**
- Images upload but content is empty
- Error: "Tesseract not found"

**Solution:**

Install Tesseract OCR on your backend server:

**Windows:**
```bash
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
# Install and add to PATH
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

**Mac:**
```bash
brew install tesseract
```

### ❌ Issue 7: YouTube Ingest Fails

**Symptoms:**
- Error: "No transcript available"
- YouTube URL doesn't work

**Common Causes:**
1. Video has no captions/subtitles
2. Video is private or age-restricted
3. Invalid YouTube URL

**Solutions:**
- Only use videos with captions enabled
- Use public videos
- Verify URL format: `https://www.youtube.com/watch?v=VIDEO_ID`

### ❌ Issue 8: Web Scraping Fails

**Symptoms:**
- Error: "Failed to extract content"
- Web URL doesn't ingest

**Common Causes:**
1. Website blocks scraping
2. Website requires authentication
3. Invalid URL

**Solutions:**
- Try a different website
- Use public, accessible pages
- Verify URL starts with `http://` or `https://`

## Debugging Steps

### Enable Detailed Logging

**Step 1: Check Browser Console**
1. Press F12 to open DevTools
2. Go to Console tab
3. Try uploading again
4. Look for detailed error messages (now added!)

**Step 2: Check Backend Logs**
Look at your backend terminal for error messages

**Step 3: Check Network Tab**
1. Press F12 → Network tab
2. Try uploading
3. Click on the failed request
4. Check:
   - Status code
   - Response
   - Headers

## Verification Checklist

Before uploading, verify:

- [ ] Backend is running (`python app.py`)
- [ ] Backend shows: "Running on http://127.0.0.1:5000"
- [ ] `http://localhost:5000/health` returns success
- [ ] File is under 16MB
- [ ] File type is supported (PDF, TXT, Images)
- [ ] No firewall blocking localhost:5000
- [ ] Browser console shows no CORS errors

## Testing Upload Manually

### Test 1: Health Check
```bash
curl http://localhost:5000/health
```

Expected:
```json
{"success": true, "status": "healthy"}
```

### Test 2: Upload Test File
```bash
# Create a test file
echo "This is a test document" > test.txt

# Upload it
curl -X POST http://localhost:5000/api/ingest/upload \
  -F "file=@test.txt"
```

Expected:
```json
{
  "success": true,
  "message": "File ingested successfully: test.txt",
  ...
}
```

### Test 3: Check Stats
```bash
curl http://localhost:5000/api/ingest/stats
```

Expected:
```json
{
  "success": true,
  "total_documents": 1,
  ...
}
```

## Still Having Issues?

### Collect Debug Information

1. **Browser Console Output**:
   - Press F12 → Console
   - Copy all errors

2. **Backend Terminal Output**:
   - Copy error messages from terminal

3. **Network Request Details**:
   - F12 → Network → Failed request
   - Check Status, Response, Headers

4. **System Information**:
   - OS: Windows/Linux/Mac
   - Browser: Chrome/Firefox/etc
   - Backend Python version
   - Frontend running on which port?

### Check These Files

1. `services/geminiService.ts` - Line 4:
   ```typescript
   const API_BASE_URL = 'http://localhost:5000';
   ```

2. Backend configuration (if you have access):
   - CORS settings
   - Max file size settings
   - Allowed file types

## Quick Reference

| Issue | Most Likely Cause | Quick Fix |
|-------|------------------|-----------|
| Red status indicator | Backend not running | `python app.py` |
| "Failed to fetch" | Backend offline | Start backend |
| "File too large" | File > 16MB | Compress file |
| "File type not allowed" | Unsupported format | Use PDF/TXT |
| "CORS blocked" | CORS not enabled | Fix backend CORS |
| Image upload empty | No Tesseract | Install Tesseract OCR |
| YouTube fails | No captions | Use video with captions |

## Useful Commands

```bash
# Check if backend is running
curl http://localhost:5000/health

# Check database stats
curl http://localhost:5000/api/ingest/stats

# Test file upload
curl -X POST http://localhost:5000/api/ingest/upload -F "file=@yourfile.pdf"

# View backend logs (if using systemd)
journalctl -u rag-backend -f

# Kill process on port 5000 (if stuck)
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

## Prevention Tips

✅ **Always start backend before frontend**  
✅ **Keep backend terminal open to see errors**  
✅ **Check file size before uploading**  
✅ **Verify file format is supported**  
✅ **Test with small files first**  
✅ **Monitor browser console for warnings**

---

**Last Updated**: February 3, 2026  
**For More Help**: Check INTEGRATION_GUIDE.md and API_DOCS.md
