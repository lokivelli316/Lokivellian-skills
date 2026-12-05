---
name: canvas
description: >
  This is your primary tool for creating durable, user-facing artifacts that you'll likely inspect, edit, preview, copy, export, or iterate on. A canvas is a standalone deliverable— like a document, code file, React UI, HTML page, slide deck, diagram, SVG, or table—that exists separately from our chat conversation.
metadata:
  provenance: MISTRAL_RECOVERED
  source_name: canvas
  source_document: complete-lokivellian-&-general-skills-directory.pdf
  source_drive_id: 1LiRFkHMAHEKA5FBxJCmtzSNJ8YvGQ8A-
  recovery: source-extracted
---

# canvas

## Source-preserved Mistral definition

canvas
Full Description: This is your primary tool for creating durable, user-facing artifacts that you'll
likely inspect, edit, preview, copy, export, or iterate on. A canvas is a standalone deliverable—
like a document, code file, React UI, HTML page, slide deck, diagram, SVG, or table—that
exists separately from our chat conversation.
Key Features:
Multiple Canvas Types: Supports text/markdown, code, react, text/html, slides,
mermaid, image/svg+xml, and table
Persistent Storage: Canvases are saved and can be revisited, edited, and built upon
over time
Frontmatter System: Each canvas has metadata (name, title, type, language) for
organization
Targeted Editing: Use search_replace for precise modifications to existing canvases
Full File Control: For new canvases or major changes, use write_file with complete
content
Automatic Rendering: Canvases are automatically displayed in a separate panel for
easy viewing
No File Path References: Users interact with canvases by name or title, not filesystem
paths
Canvas Types Explained:
text/markdown: Rich prose documents with full Markdown support
code: Source code files with syntax highlighting (specify language)
react: Interactive UI components and applications
text/html: Self-contained web pages rendered in iframes
slides: Marp Markdown slide decks (use --- between slides)
mermaid: Raw Mermaid diagram source code
image/svg+xml: Raw SVG vector graphics
table: Standalone Markdown tables with proper formatting
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• When to Use:
Creating any deliverable you want to keep, edit, or reference later
Need a document, code file, UI, or other standalone artifact
Want to organize information outside of chat
Need to create something that will be iterated on over time
Producing outputs that need to be shared, exported, or published
Example Use Cases:
"Create a document outlining my Lokivellian universe timeline"
"Make a React UI for exploring my character relationships"
"Generate an SVG diagram of my Dual Foundation puzzle structure"
"Create a slide deck for my upcoming presentation on Lokivellian Ethics"
"Build a code file for processing my publication data"
"Design a Mermaid diagram showing the connections between my works"
What It Does:
Determines the appropriate canvas type based on your request
Creates a new canvas directory with the proper structure
Generates the CANVAS.md file with correct frontmatter and content
For code/react/html canvases, ensures proper formatting without extra Markdown
For existing canvases, can make targeted edits using search_replace
Automatically renders the canvas in a separate panel
Maintains all canvases for future access and editing
Output Examples:
Complete documents in the rich markdown editor
Executable code files with proper syntax highlighting
Interactive React applications
Self-contained web pages
Presentation slide decks
Vector graphics and diagrams
Standalone data tables
Best Practices:
Choose descriptive, kebab-case names for canvases (e.g., "lokivellian-timeline")
Use the most specific canvas type appropriate for your content
For code canvases, include the language in frontmatter
Use search_replace for small edits to existing canvases
Use write_file for creating new canvases or major rewrites
Remember that canvases are for user-facing artifacts, not internal work
Limitations:
Canvas names and frontmatter names must match exactly
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
1. 
2. 
3. 
4. 
5. 
6. 
7. 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
• Each canvas directory can only contain CANVAS.md
Canvas renames and deletions are not supported
Some canvas types have specific formatting requirements
