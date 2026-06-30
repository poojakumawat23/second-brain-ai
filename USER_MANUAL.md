# Second Brain AI - User Manual

Welcome to Second Brain AI! This manual will guide you through using the application to manage your documents and knowledge base.

## 📚 Table of Contents

- [Getting Started](#getting-started)
- [Authentication](#authentication)
- [Uploading Documents](#uploading-documents)
- [Viewing Structured Data](#viewing-structured-data)
- [Chatting with Documents](#chatting-with-documents)
- [Managing Your Knowledge Base](#managing-your-knowledge-base)
- [Tips and Best Practices](#tips-and-best-practices)
- [Troubleshooting](#troubleshooting)

## Getting Started

### System Requirements

- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection (for initial setup only)
- Telegram account (for authentication)

### Accessing the Application

1. Open your web browser
2. Navigate to the application URL
3. Authenticate using the QR code system (see Authentication section)

## Authentication

Second Brain AI uses a secure QR code authentication system powered by Telegram.

### Authentication Steps

1. **Open the Application**: Navigate to the web app URL
2. **View QR Code**: A QR code will be displayed on the screen
3. **Open Telegram**: Launch Telegram on your phone or desktop
4. **Find the Bot**: Search for the Second Brain AI bot username
5. **Start the Bot**: Send `/start` to initiate the bot
6. **Scan QR Code**: Use your phone's camera or QR scanner to scan the code
7. **Click Authentication Link**: Tap the authentication link that appears
8. **Authenticate**: Click the "🔐 Authenticate" button in Telegram
9. **Success**: You'll be automatically logged in to the web app

### Session Management

- QR codes expire after **5 minutes** for security
- Each QR code can only be used once
- You can generate a new QR code by clicking "Generate New QR Code"
- Your session remains active until you close the browser

## Uploading Documents

### Supported File Types

- **PDF** (.pdf) - Portable Document Format
- **PowerPoint** (.pptx) - Presentation files
- **Text** (.txt) - Plain text files

### Upload Process

1. **Locate Upload Panel**: Find the upload section in the sidebar
2. **Select File**: Click "Choose File" or drag and drop your document
3. **Upload**: Click the upload button or wait for automatic upload
4. **Processing**: The system will:
   - Extract text from the document
   - Clean and preprocess the content
   - Split into intelligent chunks
   - Store in the local database
   - Generate structured data

### Upload Tips

- Ensure your PDFs are text-based (not scanned images)
- For scanned PDFs, use OCR software first
- Keep file sizes reasonable (under 50MB recommended)
- Use descriptive filenames for easier management

## Viewing Structured Data

After uploading a document, you'll see structured information in the right panel:

### Document Metadata

- **Filename**: Name of the uploaded file
- **File Type**: Format (PDF, PPTX, TXT)
- **File Size**: Size in bytes
- **Text Length**: Number of characters extracted
- **Chunks Created**: Number of document segments

### Structured Information

The system automatically extracts:
- **Title**: Document title (if detected)
- **Summary**: Brief overview of content
- **Key Points**: Main topics and concepts
- **Text Preview**: First 1000 characters of extracted text

### Processing Status

- ✅ **Success**: Document processed successfully
- ⚠️ **Stored**: File uploaded but not processed (unsupported format)
- ❌ **Error**: Processing failed (check error message)

## Chatting with Documents

### Asking Questions

1. **Type Your Question**: Enter your question in the chat input
2. **Select Language**: Choose your preferred language (English, Hindi, Telugu)
3. **Submit**: Press Enter or click the send button
4. **View Answer**: The AI will provide an answer based on your documents

### Chat Features

- **Context-Aware Answers**: Responses based on your uploaded documents
- **Source References**: See which documents were used for the answer
- **Multi-Language Support**: Ask questions in different languages
- **Document-Specific Chat**: Filter chat to specific documents

### Best Practices for Chat

- Be specific with your questions
- Use clear, concise language
- Ask one question at a time for best results
- Reference specific topics when possible

## Managing Your Knowledge Base

### Document Organization

- Documents are stored locally in SQLite database
- Each document gets a unique ID
- Chunks are indexed for fast retrieval
- Metadata is preserved for easy searching

### Data Storage

- All data is stored locally on your device
- No cloud synchronization
- Complete privacy and offline access
- Export capabilities (coming soon)

### Performance Tips

- Upload documents in batches for better organization
- Regularly review and clean up old documents
- Use meaningful filenames
- Keep documents under 50MB for optimal performance

## Tips and Best Practices

### Document Preparation

1. **Clean Documents**: Remove unnecessary pages before uploading
2. **Text-Based PDFs**: Use text-based PDFs instead of scanned images
3. **Structured Content**: Well-organized documents yield better results
4. **Multiple Formats**: Upload related documents in different formats

### Getting Better Answers

1. **Specific Questions**: Ask specific, focused questions
2. **Context**: Provide context in your questions
3. **Iterative Chat**: Follow up on previous answers
4. **Language Selection**: Choose the language that matches your documents

### System Optimization

1. **Regular Updates**: Keep the application updated
2. **Browser Cache**: Clear cache if you experience issues
3. **File Management**: Organize documents in folders before upload
4. **Network**: Ensure stable connection during upload

## Troubleshooting

### Common Issues

#### Upload Fails

**Problem**: Document won't upload

**Solutions**:
- Check file format (PDF, PPTX, TXT only)
- Verify file size (under 50MB recommended)
- Ensure stable internet connection
- Try a different browser
- Check browser console for errors

#### No Text Extracted

**Problem**: "No readable text was extracted" error

**Solutions**:
- Ensure PDF is text-based, not scanned
- Use OCR software for scanned documents
- Try converting to TXT format first
- Check if PDF is password protected

#### Chat Not Responding

**Problem**: Chat doesn't provide answers

**Solutions**:
- Verify documents are uploaded and processed
- Check that documents contain relevant information
- Try rephrasing your question
- Ensure backend server is running
- Check browser console for errors

#### QR Code Not Working

**Problem**: Can't authenticate with QR code

**Solutions**:
- QR codes expire after 5 minutes - generate a new one
- Ensure Telegram bot is accessible
- Check that you clicked "Authenticate" button in Telegram
- Try refreshing the page
- Verify backend is running

#### Slow Performance

**Problem**: Application is slow or unresponsive

**Solutions**:
- Reduce document size
- Close unnecessary browser tabs
- Clear browser cache
- Check system resources
- Restart the application

### Getting Help

If you encounter issues not covered here:

1. **Check Documentation**: Review AUTHENTICATION.md and README.md
2. **Search Issues**: Look for similar issues in the repository
3. **Report Issue**: Create a new issue with:
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - System information

### Contact Support

- **Repository**: https://code.swecha.org/Pooja_kumawat/second-brain-ai
- **Issues**: Use the GitHub/GitLab issue tracker
- **Documentation**: Check README.md and AUTHENTICATION.md

## Keyboard Shortcuts

- **Enter**: Submit chat message
- **Ctrl+Enter**: New line in chat (when composing)
- **Escape**: Close modals/dialogs

## Privacy and Data

- All documents are stored locally on your device
- No data is sent to external servers (except Telegram for authentication)
- You have full control over your data
- Clear browser data to remove all stored information

## Updates and Versions

- Check for updates regularly
- Review CHANGELOG.md for new features
- Follow the repository for announcements
- Update both backend and frontend for best experience

---

**Thank you for using Second Brain AI!** 🚀

For the latest updates and support, visit our repository.